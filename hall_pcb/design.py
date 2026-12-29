"""Hall-sensor key boards: the one source of parts, nets and placement.

One board per side of the instrument [given]: the environment variable
HALL_BOARD picks "discant" (default) or "bass". Every key of ../switch_hall/ has
a linear Hall sensor on the board's underside, exactly under its axis; ADS7128
8-channel I2C ADCs digitise them; no controller on the board [given]. The ESP32
in the bass reads them: the discant over the existing 5-wire bus through the
bellows, the bass on the ESP32's second I2C bus inside the bass box (the ADCs'
eight addresses would not cover both boards on one bus).

Board frame (millimetres): X along the rows, Y across them in the board's plane,
0 on the row-0 keys' axes. Side "B" is the board's underside, where every part
sits; the top carries only copper, so the cover with the key tubes lies flat on it.

gen_pcb.py writes the board, route.py routes it, gen_sch.py draws the schematic.
"""
import math, os

BOARD = os.environ.get("HALL_BOARD", "discant")
assert BOARD in ("discant", "bass"), BOARD
PCB_T = 1.6
PITCH = 20
SENS_EL = 0.55                       # Hall element below the package's mounting face [unverified]

MARGIN_X = 8                         # outermost key's axis to the slanted end
MARGIN_Y = 8                         # first / last row's axis to the front / back edge
HOLE_D = 2.2                         # M2 screws: cover through the board into the housing

if BOARD == "discant":
    # --- staircase, as ../discant/ and ../switch_hall/key.scad -------------------
    STAIR = (10, 16, 3)                  # row k+1 relative to row k: x, y, z
    ROWS = 4
    N_HOLES = 13                         # row k has 13 - k keys
    D = math.hypot(STAIR[1], STAIR[2])   # rows apart in the board's plane: 16.279
    TAN = STAIR[2] / STAIR[1]            # the board's tilt against each row: 10.6 deg
    # the key's axis is vertical, the board tilted: it meets the sensor's element this far
    # down the slope from where it meets the board's top
    SENS_DY = -(PCB_T + SENS_EL) * TAN
    def key_xy(k, h):
        """key h (1-based) of row k on the board"""
        return (-120 + (h - 1) * PITCH + k * STAIR[0], k * D)
    KEYS = [(k, h) for k in range(ROWS) for h in range(1, N_HOLES - k + 1)]
    # outline: a trapezoid, its slanted ends parallel to the staircase's ends
    Y_FRONT, Y_BACK = -MARGIN_Y, (ROWS - 1) * D + MARGIN_Y
    def x_left(y):  return -120 - MARGIN_X + STAIR[0] * y / D
    def x_right(y): return 120 + MARGIN_X - STAIR[0] * y / D
    # SCREWS on a regular grid [given 2026-11-14: regular, stiff enough]: in each gap between
    # two rows every GRID mm, in the middle of three keys [given 2026-11-15: not half way
    # between two, which left 9.5 to their axes]: two of row g and the one of row g+1
    # between them, equally far from all three (TRI_Y up from row g, 11.2 from each axis;
    # the tubes' shrouds end at 5.1), so the lines step 10 per row as the staircase does;
    # a line in front of row 0 and one behind row 3, half way between their keys (11.2 as
    # well). The ADCs sit between the screws (ADC_SLOTS), on the gaps' middle lines.
    GRID = 40
    TRI_Y = (D * D - (PITCH / 2) ** 2) / (2 * D)     # 5.07: the three keys' circumcentre
    FRONT_Y = 3.5        # the front line in front of row 0 [given 2026-11-15: at 5 the thumb bar
                         # stood 0.9 into a 3 mm screwdriver's way; 10.6 from the keys' axes]
    def _line(y, x0):
        return [(x0 + GRID * j, y) for j in range(-8, 9) if x_left(y) + 6 <= x0 + GRID * j <= x_right(y) - 6]
    HOLES = (_line(-FRONT_Y, -110) + [h for g in range(ROWS - 1) for h in _line(g * D + TRI_Y, -110 + 10 * g)]
             + _line(3 * D + 5.0, -60))
    ADC_SLOTS = {g: [x + GRID / 2 for x, y in _line((g + 0.5) * D, -115 + 10 * g)] for g in range(ROWS - 1)}
    TITLE = "Discant Hall-sensor board"
    BUS_TITLE = "Bus to the ESP32 in the bass (through the bellows)"
else:
    # --- bass: 2 x 9 keys, as ../bass/layout.scad: front row x = -80 .. 80 at y = 0,
    # back row x = -70 .. 90 at y = 14 [given 2026-11-21, was 16] and 10 mm higher. The board is flat under both
    # rows [chosen]: the back row's tubes and collars are 10 mm longer, so the sensor sees
    # the same magnet travel and nothing is tilted.
    STAIR = (10, 14, 0)
    ROWS = 2
    N_HOLES = 9
    D = 14.0
    TAN = 0.0
    SENS_DY = 0.0
    def key_xy(k, h):
        return (-80 + (h - 1) * PITCH + k * STAIR[0], k * D)
    KEYS = [(k, h) for k in range(ROWS) for h in range(1, N_HOLES + 1)]
    # outline: a parallelogram, both ends slanting with the rows' 10 mm offset
    Y_FRONT, Y_BACK = -MARGIN_Y, (ROWS - 1) * D + MARGIN_Y
    def x_left(y):  return -80 - MARGIN_X + STAIR[0] * y / D
    def x_right(y): return 80 + MARGIN_X + STAIR[0] * y / D
    # SCREWS on a regular grid, as the discant's: in the gap every GRID mm in the middle of
    # three keys [given 2026-11-15], two of the front row and the back row's key between
    # them (TRI_Y up from the front row, 10.6 from each axis); a line in front of the front
    # row and one behind the back row, half way between their keys (J1 sits between the
    # front keys at -80 and -60). The back line also carries the stored discant's sockets
    # (../bass/link.scad, at x -20 and 30). The ADCs stay on the gap's middle line.
    GRID = 40
    TRI_Y = (D * D - (PITCH / 2) ** 2) / (2 * D)     # 3.43: the three keys' circumcentre
    def _line(y, x0):
        return [(x0 + GRID * j, y) for j in range(-8, 9) if x_left(y) + 6 <= x0 + GRID * j <= x_right(y) - 6]
    HOLES = _line(-5.0, -50) + _line(TRI_Y, -70) + _line(D + 5.0, -40)
    ADC_SLOTS = {0: [x + GRID / 2 for x, y in _line(0.5 * D, -75)]}
    TITLE = "Bass Hall-sensor board"
    BUS_TITLE = "Second I2C bus of the ESP32 (inside the bass box)"

OUTLINE = [(x_left(Y_FRONT), Y_FRONT), (x_right(Y_FRONT), Y_FRONT),
           (x_right(Y_BACK), Y_BACK), (x_left(Y_BACK), Y_BACK)]
# the outline's corners rounded [given 2026-11-21: as the bass's case, R 4]: the discant's
# housing and cover follow the board at 0.3 + 1.2, so its corners are the board's, grown;
# the bass's board lies inside a wider deck (CORNER_R 0)
CORNER_R = 4.0 if BOARD == "discant" else 0.0


def outline_path():
    """the outline as ("line", a, b) and ("arc", start, mid, end), corners rounded by
    CORNER_R (an arc tangent to both edges), board frame"""
    import math
    o, n, out, cut = OUTLINE, len(OUTLINE), [], []
    for i in range(n):
        p, a, b = o[i], o[i - 1], o[(i + 1) % n]
        u = ((a[0] - p[0]), (a[1] - p[1])); v = ((b[0] - p[0]), (b[1] - p[1]))
        lu, lv = math.hypot(*u), math.hypot(*v); u = (u[0] / lu, u[1] / lu); v = (v[0] / lv, v[1] / lv)
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        if CORNER_R <= 0:
            cut.append((p, p, p)); continue
        t = CORNER_R / math.tan(ang / 2)                       # tangent points from the corner
        s0 = (p[0] + u[0] * t, p[1] + u[1] * t); s1 = (p[0] + v[0] * t, p[1] + v[1] * t)
        bis = (u[0] + v[0], u[1] + v[1]); lb = math.hypot(*bis); bis = (bis[0] / lb, bis[1] / lb)
        c = CORNER_R / math.sin(ang / 2)                       # corner to the arc's centre
        ctr = (p[0] + bis[0] * c, p[1] + bis[1] * c)
        mid = (ctr[0] - bis[0] * CORNER_R, ctr[1] - bis[1] * CORNER_R)
        cut.append((s0, mid, s1))
    for i in range(n):
        if CORNER_R > 0:
            out.append(("arc", cut[i][0], cut[i][1], cut[i][2]))
        out.append(("line", cut[i][2], cut[(i + 1) % n][0]))
    return out

# --- parts --------------------------------------------------------------------
C = []
def part(ref, value, fp, pins, pos=None, side="B", rot=0, pinfo=None, group=None, title=None):
    C.append(dict(ref=ref, value=value, fp=fp, pins=pins, pos=pos, side=side, rot=rot,
                  pinfo=pinfo or {}, group=group, title=title))

R0402 = "Resistor_SMD:R_0402_1005Metric"
C0402 = "Capacitor_SMD:C_0402_1005Metric"
C0805 = "Capacitor_SMD:C_0805_2012Metric"
SOT23 = "Package_TO_SOT_SMD:SOT-23"
SOT236 = "Package_TO_SOT_SMD:SOT-23-6"
# TI RTE (WQFN-16, 3 x 3, 0.5 pitch); exposed pad assumed 1.68 square [unverified]
WQFN16 = "Package_DFN_QFN:WQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm"
JST5 = "Connector_JST:JST_SH_BM05B-SRSS-TB_1x05-1MP_P1.00mm_Vertical"
# side entry, about 2.95 high [unverified]: the discant's housing stays thin under it
JST5_SIDE = "Connector_JST:JST_SH_SM05B-SRSS-TB_1x05-1MP_P1.00mm_Horizontal"

# sensors: DRV5055A2 (+-42 mT; A3 +-85 before 2026-11-26), SOT-23: 1 VCC, 2 OUT, 3 GND [datasheet]; 100 nF beside it
# (the datasheet asks for at least 10 nF)
def key_net(k, h): return f"KEY{k}_{h}"
for n, (k, h) in enumerate(KEYS):
    x, y = key_xy(k, h)
    part(f"U{100 + n + 1}", "DRV5055A2QDBZR", SOT23, {"1": "+3V3", "2": key_net(k, h), "3": "GND"},
         (x, y + SENS_DY), group="sensors", pinfo={"1": "VCC", "2": "OUT", "3": "GND"},
         title=f"row {k}, key {h}")
    part(f"C{100 + n + 1}", "100n", C0402, {"1": "+3V3", "2": "GND"}, (x + 2.7, y + SENS_DY), rot=90,
         group="sensors")

# ADCs: ADS7128IRTER [datasheet SBAS868A] (chosen 2026-11-15 over the ADS7138: same pins,
# address table and registers, plus RMS/ZCD; JLCPCB stocks it at a third of the price); pins: AIN2..AIN5 1..4, AIN6 5, AIN7 6,
# AVDD 7, DECAP 8, GND 9, DVDD 10, ADDR 11, ALERT 12, SCL 13, SDA 14, AIN0 15,
# AIN1 16, thermal pad to GND. ALERT is its own pin, so all 8 channels are inputs.
ADC_AIN = {"15": 0, "16": 1, "1": 2, "2": 3, "3": 4, "4": 5, "5": 6, "6": 7}
# address by a resistor on ADDR: none -> 10h; to GND 11k/33k/100k -> 11h/12h/13h;
# to DECAP 100k/33k/11k/0R -> 14h/15h/16h/17h [datasheet Table 2]
ADDR_R = [None, ("11k", "GND"), ("33k", "GND"), ("100k", "GND"), ("100k", "DECAP"), ("33k", "DECAP")]

if BOARD == "discant":
    # which keys each ADC reads: rows 0 and 1 (less the rightmost of row 1) by the three
    # lower ADCs, between rows 0 and 1; the rest by the three upper ones, between rows 2 and 3
    lower = sorted([(k, h) for k, h in KEYS if k == 0 or (k == 1 and h < N_HOLES - 1)], key=lambda q: key_xy(*q)[0])
    upper = sorted([(k, h) for k, h in KEYS if (k, h) not in lower], key=lambda q: key_xy(*q)[0])
    GROUPS = [lower[0:8], lower[8:16], lower[16:24], upper[0:7], upper[7:14], upper[14:22]]
    ADC_Y = [0.5 * D] * 3 + [2.5 * D] * 3
else:
    # three ADCs between the rows, six keys each, by X
    both = sorted(KEYS, key=lambda q: key_xy(*q)[0])
    GROUPS = [both[0:6], both[6:12], both[12:18]]
    ADC_Y = [0.5 * D] * 3
assert sum(len(g) for g in GROUPS) == len(KEYS) and all(len(g) <= 8 for g in GROUPS)
_taken = []
for a, g in enumerate(GROUPS):
    # the slot between two screws nearest the keys' middle, in the ADC's gap
    gap = round(ADC_Y[a] / D - 0.5)
    xm = sum(key_xy(*q)[0] for q in g) / len(g)
    x = min((sl for sl in ADC_SLOTS[gap] if sl not in _taken), key=lambda sl: abs(sl - xm))
    _taken.append(x)
    pins = {"7": "+3V3", "8": f"DECAP{a}", "9": "GND", "10": "+3V3", "11": f"ADDR{a}", "12": "INT",
            "13": "SCL", "14": "SDA", "17": "GND"}
    # channels: gen_pcb.py assigns the keys to the AIN pins by angle round the chip, so
    # the tracks fan out without crossing; it writes the table to <board>/channels.json
    for p in ADC_AIN: pins[p] = None
    part(f"U{a + 1}", "ADS7128IRTER", WQFN16, pins, (x, ADC_Y[a]), group="adc",
         title=f"ADC {a}, address {0x10 + a:02X}h",
         pinfo={**{p: f"AIN{c}" for p, c in ADC_AIN.items()}, "7": "AVDD", "8": "DECAP", "9": "GND",
                "10": "DVDD", "11": "ADDR", "12": "ALERT", "13": "SCL", "14": "SDA", "17": "EP"})
    part(f"C{10 * a + 11}", "1u", C0402, {"1": "+3V3", "2": "GND"}, group="adc")       # AVDD
    part(f"C{10 * a + 12}", "1u", C0402, {"1": f"DECAP{a}", "2": "GND"}, group="adc")  # DECAP
    part(f"C{10 * a + 13}", "1u", C0402, {"1": "+3V3", "2": "GND"}, group="adc")       # DVDD
    if ADDR_R[a]:
        v, to = ADDR_R[a]
        part(f"R{a + 1}", v, R0402, {"1": f"ADDR{a}", "2": f"DECAP{a}" if to == "DECAP" else "GND"}, group="adc")
    else:
        # 10h: ADDR left open; the net still needs its pin alone
        pins["11"] = None
GROUP_OF = {q: a for a, g in enumerate(GROUPS) for q in g}

# small parts round each ADC: (ref suffix, pin it serves), placed by gen_pcb.py
# and, where given, where it sits along the chip's side: at pin a's place moved by f times
# the pitch towards pin b (default: the pin's own place spread 2.6 times from the middle).
# The DVDD cap goes out past pin 9 and the address resistor in front of pins 10/11, so
# ALERT (pin 12, the corner) has a straight way out; in front of it the resistor and
# its ADDR track boxed it in together with SCL coming round the corner.
ADC_SMALL = [("C{}1", "7", None), ("C{}2", "8", None), ("C{}3", "10", ("9", "10", -0.8)),
             ("R{}", "11", ("11", "10", 0.7))]

# connector: JST SH 5 pins, vertical, underside, as on the earlier contact-key boards:
# pins along X from -X: INT, 3V3, SDA, SCL, GND
# discant [chosen 2026-11-15]: no connector. The bus comes from the bass through the gauges'
#   contacts, whose five wires come down the contact boss into a channel under the board's
#   back edge (../discant/gauge_link.scad) and up through J1, a row of wire pads in the
#   middle of the back edge, soldered on the top. J2 and J3 take the gauges' leads the same
#   way, and U7, a NAU7802, reads them: the link board beside the gauges is gone.
WIRE3 = "Connector_PinHeader_2.00mm:PinHeader_1x03_P2.00mm_Vertical"   # wire pads, no header fitted
WIRE5 = "Connector_PinHeader_2.00mm:PinHeader_1x05_P2.00mm_Vertical"
SOIC16 = "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"
L0402 = "Inductor_SMD:L_0402_1005Metric"
if BOARD == "discant":
    WIRE_Y = Y_BACK - 1.8                      # the pad rows' line, 1.8 inside the back edge
    NAU_ROT = float(os.environ.get("HALL_NAU_ROT", 270))   # pins 1-8 (analog) towards the back edge
    CONN_XY = (0.0, WIRE_Y)
    # a pad row's footprint has its origin at pin 1; turned 90 deg on the underside the row
    # runs from there towards -X: pin 1 sits half the row's length on +X of its middle
    part("J1", "contacts", WIRE5, {"1": "INT", "2": "+3V3", "3": "SDA", "4": "SCL", "5": "GND"},
         (CONN_XY[0] + 4.0, WIRE_Y), rot=90, group="bus", title=BUS_TITLE,
         pinfo={"1": "INT", "2": "3V3", "3": "SDA", "4": "SCL", "5": "GND"})
    part("C1", "10u", C0805, {"1": "+3V3", "2": "GND"}, (-10.5, 43.6), rot=0, group="bus")
    # pull-ups: INT here (the ALERTs are open drain); SDA/SCL fitted as well, parallel to the
    # main board's 2k2: 1k5 together, see spec.md
    for i, (r, v, n) in enumerate([("R11", "10k", "INT"), ("R12", "4k7", "SDA"), ("R13", "4k7", "SCL")]):
        part(r, v, R0402, {"1": n, "2": "+3V3"}, (-2.2 + 1.2 * i, 40.8), rot=90, group="bus")
    # ESD on the bus [2026-11-19, docs/review/hall_pcb.md MINOR: the contact pads lie open while the
    # halves are apart, straight to the ADCs]: SRV05-4 as on the main board, in the middle lane
    # the bus takes from J1 (nearer J1 the wire pads and the NAU7802 leave no room)
    part("U8", "SRV05-4", SOT236, {"1": "SDA", "2": "GND", "3": "SCL", "4": "INT", "5": "+3V3", "6": None},
         (-4.85, 40.6), rot=0, group="bus",
         pinfo={"1": "IO1", "2": "VN", "3": "IO2", "4": "IO3", "5": "VP", "6": "IO4"})
    # --- the gauges' ADC: NAU7802SGI (SOP-16) [datasheet: Nuvoton NAU7802 Rev 2.6] --------
    # AVDD from +3V3 through a ferrite (its LDO stays off, the power-on default): the
    # half bridges' excitation (J2/J3 E+) and REFP are AVDD, so the reading is ratiometric.
    # Each gauge is a half bridge (../strain_gauge/spec.md): its middle against a 10k/10k
    # divider of AVDD (0.1 %, 25 ppm/K, the two side by side), through 47R each into the
    # channel, 100 nF across (the datasheet's input filter). XIN/XOUT open (internal RC
    # oscillator); DRDY open (the ESP32 polls it). Address 2Ah, fixed.
    NAU = {"1": "AVDD", "2": "VIN1N", "3": "VIN1P", "4": "VIN2N", "5": "VIN2P", "6": "VBG", "7": "GND",
           "8": "GND", "9": "GND", "10": None, "11": None, "12": None, "13": "SCL", "14": "SDA",
           "15": "+3V3", "16": "AVDD"}
    part("U7", "NAU7802SGI", SOIC16, NAU, (0.0, 49.4), rot=NAU_ROT,
         group="gauge", title="Gauges' ADC NAU7802, address 2Ah",
         pinfo={"1": "REFP", "2": "VIN1N", "3": "VIN1P", "4": "VIN2N", "5": "VIN2P", "6": "VBG", "7": "REFN",
                "8": "AVSS", "9": "DVSS", "10": "XIN", "11": "XOUT", "12": "DRDY", "13": "SCLK", "14": "SDIO",
                "15": "DVDD", "16": "AVDD"})
    part("FB1", "600R @ 100 MHz", L0402, {"1": "+3V3", "2": "AVDD"}, (-7.0, 43.6), rot=0, group="gauge")
    part("C2", "10u", C0402, {"1": "AVDD", "2": "GND"}, (-7.0, 44.8), rot=0, group="gauge")
    part("C3", "100n", C0402, {"1": "AVDD", "2": "GND"}, (-6.4, 46.3), rot=0, group="gauge")
    part("C4", "1u", C0402, {"1": "+3V3", "2": "GND"}, (-3.6, 44.6), rot=0, group="gauge")
    part("C5", "100n", C0402, {"1": "+3V3", "2": "GND"}, (-1.5, 44.6), rot=0, group="gauge")
    part("C6", "100n", C0402, {"1": "VBG", "2": "GND"}, (6.6, 48.6), rot=90, group="gauge")
    for k, (gx, s) in enumerate([(-12.0, -1), (12.0, 1)]):
        n = k + 1
        part(f"J{n + 1}", f"gauge {'AB'[k]}", WIRE3, {"1": "AVDD", "2": f"G{n}", "3": "GND"}, (gx + 2.0, WIRE_Y), rot=90,
             group="gauge", pinfo={"1": "E+", "2": "MID", "3": "E-"})
        part(f"R{20 + 6 * k + 1}", "10k 0.1%", R0402, {"1": "AVDD", "2": f"GREF{n}"}, (s * 16.0, 51.2), group="gauge")
        part(f"R{20 + 6 * k + 2}", "10k 0.1%", R0402, {"1": f"GREF{n}", "2": "GND"}, (s * 16.0, 52.5), group="gauge")
        part(f"C{70 + k}", "100n", C0402, {"1": f"GREF{n}", "2": "GND"}, (s * 13.4, 51.85), rot=90, group="gauge")
        part(f"R{20 + 6 * k + 3}", "47R", R0402, {"1": f"G{n}", "2": f"VIN{n}P"}, (s * 9.6, 51.2), group="gauge")
        part(f"R{20 + 6 * k + 4}", "47R", R0402, {"1": f"GREF{n}", "2": f"VIN{n}N"}, (s * 9.6, 52.5), group="gauge")
        part(f"C{72 + k}", "100n", C0402, {"1": f"VIN{n}P", "2": f"VIN{n}N"}, (s * 6.6, 51.85), rot=90, group="gauge")
else:
    # bass: vertical, between keys 1 and 2 of the front row, in front of them: the plug comes
    # from below and its wires drop straight into the thin box under the deck (../bass/)
    CONN_XY = (-70.0, -4.5)
    part("J1", "BM05B-SRSS-TB", JST5, {"1": "INT", "2": "+3V3", "3": "SDA", "4": "SCL", "5": "GND", "MP": "GND"},
         CONN_XY, group="bus", title=BUS_TITLE,
         pinfo={"1": "INT", "2": "3V3", "3": "SDA", "4": "SCL", "5": "GND", "MP": "MP"})
    part("C1", "10u", C0805, {"1": "+3V3", "2": "GND"}, (-62.0, 0.5 * D), rot=90, group="bus")
    for i, (r, v, n) in enumerate([("R11", "10k", "INT"), ("R12", "4k7", "SDA"), ("R13", "4k7", "SCL")]):
        part(r, v, R0402, {"1": n, "2": "+3V3"}, (-66.0, 0.5 * D - 1.3 + 1.3 * i), group="bus")


POWER = {"+3V3"}

# JLCPCB / LCSC part numbers for the BOM, by (value, footprint) [checked 2026-11-15 at jlcpcb.com:
# all in stock; "basic" parts need no extended-part fee]
LCSC = {
    ("DRV5055A2QDBZR", SOT23): "C266131",
    ("ADS7128IRTER", WQFN16): "C2867992",
    ("NAU7802SGI", SOIC16): "C2614351",
    ("SRV05-4", SOT236): "C85364",                 # ProTek SRV05-4-P-T7, as on the main board
    ("10k 0.1%", R0402): "C190095",               # Yageo RT0402BRD0710KL, thin film, 25 ppm/K
    ("47R", R0402): "C25118",
    ("600R @ 100 MHz", L0402): "C76884",          # Murata BLM15AG601SN1D
    ("10u", C0402): "C15525",                     # basic, 6.3 V
    ("BM05B-SRSS-TB", JST5): "C160391",           # BM05B-SRSS-TB(LF)(SN)
    ("100n", C0402): "C1525",                     # basic, 16 V X7R
    ("1u", C0402): "C52923",                      # basic, 25 V X5R
    ("10u", C0805): "C15850",                     # basic, 25 V X5R
    ("10k", R0402): "C25744",                     # basic
    ("4k7", R0402): "C25900",              # basic
    ("11k", R0402): "C25749",
    ("33k", R0402): "C25779",                     # basic
    ("100k", R0402): "C25741",                    # basic
}

# The bus on the top [chosen 2026-11-14]: SDA, SCL, INT and +3V3 run from ADC to ADC, and each
# ADC's key lines fan out all round it, so on the underside alone the bus crosses every fan.
# In these lanes (X0, X1, Y0, Y1, board frame) the top costs the bus no more than the
# underside: the bus runs along each row of ADCs on the top and drops to the pins through
# vias. Elsewhere the top stays the ground plane (route.py, F_COST). The lanes form a tree,
# so the plane stays one piece round their ends.
BUS = {"SDA", "SCL", "INT", "+3V3"}
LANE_H = 3.6                         # half width: four tracks past a screw hole on the row's line
if BOARD == "discant":
    _lo, _up = 0.5 * D, 2.5 * D
    BUS_LANES = [(-101, 71, _lo - LANE_H, _lo + LANE_H),          # lower ADCs
                 (-81, 91, _up - LANE_H, _up + LANE_H),           # upper ADCs
                 (-92, -80, _lo - LANE_H, _up + LANE_H),          # between them, left of the keys' fans
                 (-6, 6, _up - LANE_H, CONN_XY[1] + 1.5)]         # up to J1 and the NAU7802, in the middle
else:
    BUS_LANES = [(-61, 71, 0.5 * D - LANE_H, 0.5 * D + LANE_H),
                 (-76, -64, CONN_XY[1] - 2.5, 0.5 * D + LANE_H)]  # from the connector up to the row
# the ADCs' turn on the board (degrees); 45 points a corner along the row, so the four sides
# face the four diagonal directions in which the keys lie (HALL_ADC_ROT to try others)
ADC_ROT = float(os.environ.get("HALL_ADC_ROT", 45))
