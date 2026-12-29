/* eziach - electrical accordion
 *
 * Copyright (C) 2026  Benno Heigl
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public License
 * as published by the Free Software Foundation; either version 2.1 of
 * the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful, but
 * WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public
 * License along with this library; if not, see
 * <https://www.gnu.org/licenses/>.
 */

// Start-up and the control loop (core 0): keys and force in, instrument.c, notes out to the
// synthesizer (core 1) and USB-MIDI. A console for bring-up, on UART0 (the TX/RX test pads)
// and over USB (usb_console.c).

#include "bus.h"
#include "config.h"
#include "force.h"
#include "history.h"
#include "instrument.h"
#include "keyio.h"
#include "keymap.h"
#include "keys.h"
#include "mapping.h"
#include "midi.h"
#include "nau7802.h"
#include "power.h"
#include "settings.h"
#include "synthesizer.h"
#include "usb_console.h"
#include "esp_console.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "freertos/task.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char *TAG = "eziach";

static const float channel_volumes[CONF_NUM_CHANNELS] = CONF_CHANNEL_VOLUMES;
static SemaphoreHandle_t lock;          // the control loop against console commands
static volatile bool log_notes = false;
// the control loop's rounds, start to start, since the last `status`: count and longest.
// A command holding the loop (play, demo, i2c ...) starts them afresh when it lets go, or
// its whole run would count as one round.
static int64_t loop_n = 0, loop_max = 0, loop_since = 0;
static portMUX_TYPE loop_mux = portMUX_INITIALIZER_UNLOCKED;
static volatile bool log_force = false; // the drift log: a CSV line every FORCE_LOG_MS (force.h)
#define FORCE_LOG_MS 100
static force_avg_t force_avg;
static TickType_t force_log_last;
static volatile float newtons = 0.0f;   // last force
static int32_t cells[2];

// ---- the instrument's output: synthesizer and USB-MIDI alike

static void out_note(uint8_t ch, uint8_t note, uint8_t vel, bool on, float cents) {
	synthesizer_note_update(ch, note, vel, on, cents);
	midi_note(ch, note, vel, on);           // USB-MIDI stays tempered
	if(log_notes)
		printf("note %s ch %d %3d %+.0f ct\n", on ? "on " : "off", ch, note, on ? cents : 0.0f);
}

static void out_volume(uint8_t v) {
	static uint8_t last = 255;
	synthesizer_change_volume(v);
	if(v != last) {
		for(int c = 0; c < CONF_NUM_CHANNELS; c++)
			midi_volume(c, (uint8_t)(v * channel_volumes[c]));
		last = v;
	}
}

static void out_all_notes_off(void) {
	synthesizer_all_notes_off();
	for(int c = 0; c < CONF_NUM_CHANNELS; c++)
		midi_all_notes_off(c);
	if(log_notes)
		printf("all notes off\n");
}

static const instrument_out_t out = {out_note, out_volume, out_all_notes_off};

// ---- the control loop

static void tare(void) {
	int64_t sum = 0;
	int n = 0;
	for(int i = 0; i < 200 && n < 16; i++) {      // 16 pairs, about 0.4 s
		int32_t s;
		if(nau7802_poll(&s, cells)) { sum += s; n++; }
		vTaskDelay(pdMS_TO_TICKS(2));
	}
	if(n)
		force_tare((int32_t)(sum / n));
	ESP_LOGI(TAG, "force tared (%d readings)", n);
}

static bool any_key_down(void) {
	for(int i = 0; i < KEYMAP_NUM_KEYS; i++)
		if(keys_get_state(i) == ON) return true;
	return false;
}

// a console command lets the control loop go on
static void console_unlock(void) {
	portENTER_CRITICAL(&loop_mux);
	loop_n = loop_max = 0;
	loop_since = 0;                           // the round that waited is not counted
	portEXIT_CRITICAL(&loop_mux);
	xSemaphoreGive(lock);
}

static void control_task(void *arg) {
	(void)arg;
	TickType_t last_check = 0;
	static char line[96];
	int64_t round_start = 0;
	for(;;) {
		int line_len = 0;
		int64_t t = esp_timer_get_time();
		portENTER_CRITICAL(&loop_mux);
		if(round_start && loop_since) {
			loop_n++;
			if(t - round_start > loop_max) loop_max = t - round_start;
		} else if(!loop_since)
			loop_since = t;
		portEXIT_CRITICAL(&loop_mux);
		round_start = t;
		xSemaphoreTake(lock, portMAX_DELAY);
		// the discant comes and goes with the plug: its ADCs and the gauges then too
		TickType_t now = xTaskGetTickCount();
		if(now - last_check > pdMS_TO_TICKS(500)) {
			last_check = now;
			if(!keyio_board_up(1)) keyio_init_board(1);
			if(power_discant_on()) {
				if(!keyio_board_up(0)) keyio_init_board(0);
				if(!nau7802_up() && nau7802_init() == ESP_OK) tare();
			}
			power_update();
		}
		keyio_scan();
		int32_t sum;
		if(nau7802_poll(&sum, cells)) {
			bool key = any_key_down();
			newtons = force_newtons(sum);
			// re-tare slowly while nothing is played (../strain_gauge/spec.md); not while
			// `force track off`
			if(!key && fabsf(newtons) < CONF_FORCE_THRESHOLD)
				force_track_zero(sum, 0.002f);
			if(log_force)
				force_avg_add(&force_avg, cells, key);
		}
		if(log_force && now - force_log_last >= pdMS_TO_TICKS(FORCE_LOG_MS)) {
			force_log_last = now;
			line_len = force_avg_line(&force_avg, (uint32_t)(now * portTICK_PERIOD_MS), line, sizeof line);
		}
		instrument_step(newtons);
		xSemaphoreGive(lock);
		if(line_len)                          // printed outside the lock: the console may wait
			printf("%s\n", line);
		vTaskDelay(1);
	}
}

// ---- bring-up console

static int cmd_status(int argc, char **argv) {
	(void)argc; (void)argv;
	float avg, peak;
	synthesizer_load(&avg, &peak);
	printf("boards: discant %s (plug %s), bass %s; gauges %s\n", keyio_board_up(0) ? "up" : "down",
	       power_discant_on() ? "in" : "out", keyio_board_up(1) ? "up" : "down", nau7802_up() ? "up" : "down");
	printf("force %+.2f N (%s), cells %ld / %ld, sign %+d%s\n", newtons, instrument_is_push() ? "push" : "pull",
	       (long)cells[0], (long)cells[1], force_get_sign(), force_tracking() ? "" : ", zero tracking off");
	int64_t now = esp_timer_get_time();
	portENTER_CRITICAL(&loop_mux);
	int64_t n = loop_n, longest = loop_max, span = loop_since ? now - loop_since : 0;
	loop_n = loop_max = 0;
	if(loop_since)
		loop_since = now;
	portEXIT_CRITICAL(&loop_mux);
	printf("control loop: %.0f rounds/s, longest %.1f ms\n", span > 0 ? n * 1e6 / span : 0.0,
	       longest / 1000.0);
	printf("synth: %d voices, load %.0f %% avg, %.0f %% peak; MIDI %s\n", synthesizer_voices(),
	       avg * 100, peak * 100, midi_mounted() ? "mounted" : "not mounted");
	printf("battery %d mV, USB %s (offers %d mA, charger input %d mA); transpose %d%s\n", power_battery_mv(),
	       power_usb() ? "yes" : "no", power_usb_offer_ma(), power_charge_limit_ma(),
	       instrument_transpose(), instrument_is_adjusting() ? ", adjusting" : "");
	return 0;
}

static int cmd_keys(int argc, char **argv) {
	(void)argc; (void)argv;
	int16_t spans[KEYMAP_NUM_KEYS];
	keys_get_spans(spans);
	printf(" idx board row key  adc ain  raw  span travel\n");
	for(int i = 0; i < KEYMAP_NUM_KEYS; i++) {
		const keymap_key_t *k = &keymap_keys[i];
		printf("%4d %5s %3d %3d  %02Xh %3d %4d %5d %+5.2f %s\n", i, k->board ? "bass" : "disc", k->row, k->key,
		       k->addr, k->ain, keyio_raw(i), spans[i], keys_get_travel(i), keys_get_state(i) == ON ? "ON" : "");
	}
	return 0;
}

static int cmd_cal(int argc, char **argv) {
	if(argc == 2 && !strcmp(argv[1], "begin")) {
		xSemaphoreTake(lock, portMAX_DELAY);
		out_all_notes_off();
		keys_cal_begin();
		console_unlock();
		printf("press every key once to the bottom, then: cal end\n");
	} else if(argc == 2 && !strcmp(argv[1], "end")) {
		xSemaphoreTake(lock, portMAX_DELAY);
		int good = keys_cal_end();
		console_unlock();
		printf("%d of %d keys calibrated%s\n", good, KEYMAP_NUM_KEYS, settings_save() == ESP_OK ? ", saved" : "");
	} else {
		printf("cal begin | cal end\n");
	}
	return 0;
}

static int cmd_sign(int argc, char **argv) {
	(void)argc; (void)argv;
	// the player pushes now: make that positive
	float n = newtons;
	if(fabsf(n) < 2.0f) {
		printf("push harder (%.2f N now) and repeat\n", n);
		return 0;
	}
	if(n < 0)
		force_set_sign(-force_get_sign());
	printf("push is %+d%s\n", force_get_sign(), settings_save() == ESP_OK ? ", saved" : "");
	return 0;
}

static int cmd_tare(int argc, char **argv) {
	(void)argc; (void)argv;
	xSemaphoreTake(lock, portMAX_DELAY);
	tare();
	console_unlock();
	return 0;
}

// the drift measurement (../strain_gauge/spec.md §4a, TODO 21): `force track off`, then
// `force log on` and capture the console (e.g. screen -L /dev/ttyACM0; grep '^F,')
static int cmd_force(int argc, char **argv) {
	bool on = argc == 3 && !strcmp(argv[2], "on");
	bool off = argc == 3 && !strcmp(argv[2], "off");
	xSemaphoreTake(lock, portMAX_DELAY);
	if(argc == 3 && !strcmp(argv[1], "log") && (on || off)) {
		memset(&force_avg, 0, sizeof force_avg);
		force_log_last = xTaskGetTickCount();
		if(on)
			printf("%s\n", FORCE_LOG_HEADER);
		log_force = on;
	} else if(argc == 3 && !strcmp(argv[1], "track") && (on || off)) {
		force_set_tracking(on);
	} else if(argc != 1) {
		console_unlock();
		printf("force | force log on|off | force track on|off\n");
		return 1;
	}
	float z = force_zero();
	bool tr = force_tracking();
	console_unlock();
	printf("force %+.2f N, zero %.1f counts; zero tracking %s; log %s\n", newtons, z, tr ? "on" : "off (not saved)",
	       log_force ? "on" : "off");
	return 0;
}

static int cmd_log(int argc, char **argv) {
	log_notes = argc == 2 && !strcmp(argv[1], "on");
	return 0;
}

static int cmd_play(int argc, char **argv) {
	// play a key's tones for the current direction, without pressing it (checks the table)
	if(argc != 4) { printf("play <board 0|1> <row> <key>\n"); return 0; }
	int i = mapping_find(atoi(argv[1]), atoi(argv[2]), atoi(argv[3]));
	if(i < 0) { printf("no such key\n"); return 0; }
	// the control loop sets the volume from the bellows every round (0 without force), so it
	// waits while the key sounds [2026-12-13: on the bench, without gauges, play was silent]
	xSemaphoreTake(lock, portMAX_DELAY);
	mapping_entry_t e = mapping_map(instrument_is_push(), i);
	out_volume(100);
	for(int n = 0; n < e.nkeys; n++) out_note(e.channel, e.keys[n] + instrument_transpose(), CONF_VELOCITY, true, e.cents[n]);
	vTaskDelay(pdMS_TO_TICKS(700));
	for(int n = 0; n < e.nkeys; n++) out_note(e.channel, e.keys[n] + instrument_transpose(), 0, false, 0.0f);
	console_unlock();
	return 0;
}

// a short waltz in C as the instrument plays it (bass note, two chord beats, a melody in
// thirds; thirds of the bar's chord tuned low), ending on 14 notes at once, the most the
// instrument sounds: to hear the synth with many voices, `status` shows the load after.
// The volume swells like the bellows: full at each bass note, falling over the bar, back up
// in its last 100 ms (a jump clicks: TinySoundFont sets a volume at once, per 64 frames).
static void demo_tones(int ch, const int *k, int n, int root, bool on) {
	for(int i = 0; i < n; i++)
		out_note(ch, k[i], on ? CONF_VELOCITY : 0, on,
		         on && (k[i] - root + 120) % 12 == 4 ? CONF_THIRD_CENTS : 0.0f);
}

// waits ms in 5 ms steps, *t ms into a swell of span_ms: the volume falls from 100 to 30,
// and in the last rise_ms goes back to 100
static void demo_wait(int ms, int *t, int span_ms, int rise_ms) {
	for(int w = 0; w < ms; w += 5, *t += 5) {
		int fall_ms = span_ms - rise_ms, v;
		if(*t < fall_ms) v = 100 - 70 * *t / fall_ms;
		else v = 30 + 70 * (*t - fall_ms) / (rise_ms ? rise_ms : 1);
		out_volume((uint8_t)(v > 100 ? 100 : v));
		vTaskDelay(pdMS_TO_TICKS(5));
	}
}

static int cmd_demo(int argc, char **argv) {
	(void)argc; (void)argv;
	static const struct { int root, bass; int mel[3][2]; } bars[] = {
		{48, 48, {{76, 79}, {72, 76}, {67, 72}}},       // C
		{43, 43, {{74, 77}, {71, 74}, {67, 71}}},       // G7
		{43, 38, {{71, 74}, {74, 77}, {77, 83}}},       // G7, bass D
		{48, 48, {{76, 79}, {72, 76}, {72, 76}}},       // C
	};
	static const int full[14] = {36, 43, 48, 52, 55, 60, 64, 67, 72, 76, 79, 84, 88, 91};
	const int beat_ms = 400;
	xSemaphoreTake(lock, portMAX_DELAY);    // the control loop would set the volume from the bellows
	out_volume(100);
	for(int rep = 0; rep < 2; rep++)
		for(unsigned b = 0; b < sizeof(bars) / sizeof(bars[0]); b++) {
			int r = bars[b].root, chord[3] = {r + 12, r + 16, r + 19}, t = 0;
			for(int beat = 0; beat < 3; beat++) {
				demo_tones(0, bars[b].mel[beat], 2, r, true);
				if(beat == 0) demo_tones(1, &bars[b].bass, 1, r, true);
				else demo_tones(2, chord, 3, r, true);
				demo_wait(beat_ms - 60, &t, 3 * beat_ms, 100);
				if(beat == 0) demo_tones(1, &bars[b].bass, 1, r, false);
				else demo_tones(2, chord, 3, r, false);
				demo_wait(60, &t, 3 * beat_ms, 100);
				demo_tones(0, bars[b].mel[beat], 2, r, false);
			}
		}
	int t = 0;
	demo_tones(0, full, 14, 48, true);
	demo_wait(2000, &t, 2000, 0);
	demo_tones(0, full, 14, 48, false);
	console_unlock();
	return 0;
}

static int cmd_history(int argc, char **argv) {
	(void)argc; (void)argv;
	history_print();
	return 0;
}

static int cmd_crash(int argc, char **argv) {
	if(argc == 2 && !strcmp(argv[1], "erase")) history_crash_erase();
	else history_crash_print();
	return 0;
}

// bring-up (../../assembly/bringup.md): who answers on either bus, by name where expected
static const char *i2c_name(int bus, uint8_t a) {
	if(a >= 0x10 && a <= 0x15) return bus == 1 ? "discant ADC (ADS7128)" : (a <= 0x12 ? "bass ADC (ADS7128)" : "?");
	if(bus == 1 && a == 0x2A) return "gauges (NAU7802)";
	if(bus == 2 && a == 0x18) return "DAC (TLV320DAC3100)";
	return "unexpected";
}
static int cmd_i2c(int argc, char **argv) {
	(void)argc; (void)argv;
	xSemaphoreTake(lock, portMAX_DELAY);
	for(int bus = 1; bus <= 2; bus++) {
		int n = 0;
		printf("bus %d (%s):", bus, bus == 1 ? "discant, through the contacts" : "bass");
		for(uint8_t a = 0x08; a < 0x78; a++)
			if(bus_probe(bus, a)) { printf("%s %02Xh %s", n ? "," : "", a, i2c_name(bus, a)); n++; }
		printf(n ? "\n" : " nothing\n");
	}
	console_unlock();
	printf("expected: bus 1 10h-15h, 2Ah (discant plugged, or DET to GND); bus 2 10h-12h, 18h\n");
	return 0;
}

static int cmd_bench(int argc, char **argv) {
	(void)argc; (void)argv;
	synthesizer_bench();
	return 0;
}

static int cmd_download(int argc, char **argv) {
	(void)argc; (void)argv;
	printf("restarting into the download mode: flash with idf.py -p /dev/ttyACM0 flash\n");
	fflush(stdout);
	usb_console_download();
	return 0;
}

static void console_init(void) {
	esp_console_repl_t *repl = NULL;
	esp_console_repl_config_t rc = ESP_CONSOLE_REPL_CONFIG_DEFAULT();
	rc.prompt = "eziach>";
	esp_console_dev_uart_config_t uc = ESP_CONSOLE_DEV_UART_CONFIG_DEFAULT();
	ESP_ERROR_CHECK(esp_console_new_repl_uart(&uc, &rc, &repl));
	static const esp_console_cmd_t cmds[] = {
		{.command = "status", .help = "boards, force, synth load, battery", .func = cmd_status},
		{.command = "keys", .help = "every key: place, ADC input, raw reading, span, travel", .func = cmd_keys},
		{.command = "cal", .help = "cal begin | cal end: each key's span (press each once to the bottom)", .func = cmd_cal},
		{.command = "sign", .help = "while pushing: make push positive", .func = cmd_sign},
		{.command = "tare", .help = "zero the force (nothing touched)", .func = cmd_tare},
		{.command = "force", .help = "force log on|off: a CSV line every 100 ms (drift); force track on|off: follow the zero", .func = cmd_force},
		{.command = "log", .help = "log on | off: print notes", .func = cmd_log},
		{.command = "play", .help = "play <board> <row> <key>: the key's tones for the current direction", .func = cmd_play},
		{.command = "demo", .help = "a waltz in C, ending on 14 notes at once (then status: the synth load)", .func = cmd_demo},
		{.command = "history", .help = "the log since the last power-on (kept over restarts and crashes)", .func = cmd_history},
		{.command = "crash", .help = "crash | crash erase: the stored crash's task, address and backtrace", .func = cmd_crash},
		{.command = "i2c", .help = "scan both buses: who answers (bring-up)", .func = cmd_i2c},
		{.command = "bench", .help = "the synth render time for 1, 3, 7, 14 notes (hold no keys)", .func = cmd_bench},
		{.command = "download", .help = "restart into the ROM's download mode over USB, to flash", .func = cmd_download},
	};
	for(unsigned i = 0; i < sizeof(cmds) / sizeof(cmds[0]); i++)
		ESP_ERROR_CHECK(esp_console_cmd_register(&cmds[i]));
	esp_console_register_help_command();
	ESP_ERROR_CHECK(esp_console_start_repl(repl));
	usb_console_start();                      // the same commands over USB
}

void app_main(void) {
	history_init();
	ESP_LOGI(TAG, "%d keys (discant and bass)", KEYMAP_NUM_KEYS);
	keys_init();
	force_init();
	ESP_ERROR_CHECK(settings_init());
	ESP_ERROR_CHECK(power_init());
	ESP_ERROR_CHECK(bus_init());
	if(synthesizer_init() != ESP_OK)
		ESP_LOGE(TAG, "no sound");
	if(midi_init() != ESP_OK)
		ESP_LOGE(TAG, "no USB-MIDI");
	instrument_init(&out);
	lock = xSemaphoreCreateMutex();
	xTaskCreatePinnedToCore(control_task, "control", 4096, NULL, 10, NULL, 0);
	console_init();
}
