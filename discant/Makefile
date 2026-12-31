# Builds every file generated from the discant's sources into ../build/discant/:
# housing, cover, the gauges with their wires, the Hall-sensor board with its part
# bodies, the 46 keys, and the 3D view view3d.html. Only what changed is rebuilt.
#   make                             everything (and the key's parts it needs)
#   make ../build/discant/cover.stl  one file (and what it needs)
#   make -j                          in parallel
#   make clean                       deletes ../build/discant/
#
# The key's parts come from ../switch_hall/, built there into ../build/switch_hall/;
# the board's data from ../hall_pcb/discant/board.scad (written by its build.sh).
# OpenSCAD writes the files each output reads (use <...>, import()) to
# ../build/discant/.deps/, so those dependencies are tracked without listing them here.

OPENSCAD ?= openscad
PYTHON   ?= python3
B        := ../build/discant
KEY      := ../build/switch_hall

BODY_STL := $(addprefix $(B)/,housing.stl cover.stl gauge_link.stl)
KEY_STL  := $(addprefix $(KEY)/,cap.stl plunger.stl magnet.stl oring.stl stop.stl \
                                cap_down.stl plunger_down.stl magnet_down.stl oring_down.stl stop_down.stl)

# the wires one colour each, for the 3D views [2026-11-26] (gauge_link.scad, ../common/strands.scad)
WIRE_COLS := red black blue yellow green
WIRE_STL  := $(B)/wires.stl $(foreach c,$(WIRE_COLS),$(B)/wires_$(c).stl)

all: $(BODY_STL) $(WIRE_STL) $(B)/board.stl $(B)/board_parts.stl $(B)/keys.stl $(B)/keys_down.stl $(B)/view3d.html

# $(call scad,source,extra options)
scad = @mkdir -p $(B)/.deps && echo "  OPENSCAD $@" && \
       $(OPENSCAD) -q --export-format binstl -o $@ -d $(B)/.deps/$(notdir $@).d $(2) $(1)

$(BODY_STL): $(B)/%.stl: %.scad
	$(call scad,$<)
$(B)/wires.stl: gauge_link.scad ../common/strands.scad
	$(call scad,$<,-D 'part="wires"')
$(B)/wires_%.stl: gauge_link.scad ../common/strands.scad
	$(call scad,$<,-D 'part="wires"' -D '$$wire_color="$*"')

# gauge_link.scad imports the gauge's STLs, built in ../strain_gauge/; the outer
# holders are part of the housing
GAUGE_STL := $(addprefix ../build/strain_gauge/,outer_holder.stl inner_holder.stl strain_gauge_plate.stl)
$(B)/gauge_link.stl $(B)/housing.stl $(WIRE_STL): $(GAUGE_STL)
$(GAUGE_STL) ../build/strain_gauge/inner_holder_detent.stl: gauge ;
gauge:
	@$(MAKE) --no-print-directory -C ../strain_gauge


# the board: laminate, and the parts' bodies on its underside
$(B)/board.stl: board.scad
	$(call scad,$<,-D 'part="board"')
$(B)/board_parts.stl: board.scad
	$(call scad,$<,-D 'part="parts"')

# the keys, at rest and pressed (springs left out, see keys.scad)
$(B)/keys.stl: keys.scad $(KEY_STL)
	$(call scad,$<)
$(B)/keys_down.stl: keys.scad $(KEY_STL)
	$(call scad,$<,-D down=true)
$(KEY_STL): key ;
key:
	@$(MAKE) --no-print-directory -C ../switch_hall

# --- 3D view: view3d.html with every part embedded (../common/embed_parts.py), one
# file that loads nothing else; NAME=stl as the page reads them
VIEW_PARTS := BOARD_TRIS=$(B)/board.stl PARTS_TRIS=$(B)/board_parts.stl \
               HOUSING_TRIS=$(B)/housing.stl COVER_TRIS=$(B)/cover.stl LINK_TRIS=$(B)/gauge_link.stl $(foreach c,$(WIRE_COLS),W_$(c)=$(B)/wires_$(c).stl) \
               CAP_TRIS=$(KEY)/cap.stl PLUNGER_TRIS=$(KEY)/plunger.stl MAGNET_TRIS=$(KEY)/magnet.stl \
               ORING_TRIS=$(KEY)/oring.stl STOP_TRIS=$(KEY)/stop.stl
$(B)/view3d.html: view3d.html ../common/embed_parts.py ../common/viewer_nav.js $(BODY_STL) $(WIRE_STL) $(B)/board.stl $(B)/board_parts.stl $(KEY_STL) ../hall_pcb/discant/board.scad
	@echo "  EMBED    $@"
	@$(PYTHON) ../common/embed_parts.py $< $@ --keys ../hall_pcb/discant/board.scad $(VIEW_PARTS)

# --- printing (print.scad, spec.md Printing): the holder's test piece as printed, on the plate
# (plate.py), and as a sliced Bambu Studio project for the X2D in PETG (../common/bambu.py;
# needs Bambu Studio: the AppImage or the Flathub app; not part of all)
$(B)/print_holder_test.stl: print.scad $(B)/housing.stl
	$(call scad,$<,-D 'part="holder_test"')
# the bass's inner holders, the cam's and the detent's, and one cam lever [2026-11-22; cam 2026-11-25]
$(B)/print_inner_cam.stl: print.scad $(GAUGE_STL)
	$(call scad,$<,-D 'part="inner_cam"')
$(B)/print_lever_one.stl: print.scad ../bass/link.scad ../strain_gauge/inner_holder.scad
	$(call scad,$<,-D 'part="lever_one"')
# the bass's lever, for both holders (../print/)
$(B)/print_lever.stl: print.scad ../bass/link.scad ../strain_gauge/inner_holder.scad
	$(call scad,$<,-D 'part="lever"')
$(B)/print_inner_detent.stl: print.scad $(GAUGE_STL) ../build/strain_gauge/inner_holder_detent.stl
	$(call scad,$<,-D 'part="inner_detent"')
$(B)/holder_test.3mf: plate.py ../common/plate3mf.py $(B)/print_holder_test.stl $(B)/print_inner_cam.stl $(B)/print_inner_detent.stl $(B)/print_lever_one.stl
	@echo "  PLATE    $@" && $(PYTHON) plate.py $(B)
# the AppImage if there is one, else the Flathub app (../common/bambu.py)
BAMBU ?= $(firstword $(wildcard $(HOME)/Applications/BambuStudio.AppImage $(HOME)/.local/bin/bambu-studio) flatpak)
bambu: $(B)/holder_test_x2d.3mf
$(B)/holder_test_x2d.3mf: ../common/bambu.py $(B)/holder_test.3mf
	@$(PYTHON) ../common/bambu.py $(BAMBU) $(B) holder_test

# --- the test print [2026-12-06] (spec.md Printing), one plate: the keys' tubes with other sizes
# of the bushing's way in (bush_slip) and its seat (bush_fit) and the screws' holes (fit_test.scad),
# the self-tapping screws' joints (screw_test.scad); as they print. `make test_print` writes
# test_print.3mf, `make test_print_bambu` the sliced X2D project, `make test_view` the 3D view.
SLIPS := 0.15 0.25 0.35 0.45
# the seat: 5.05 .. 5.25 [2026-12-06: Bambu's forum measured PETG HF holes 0.27 small; 5.00 .. 5.10
# before, which would all have printed too tight]
FITS  := 0 -0.05 -0.1 -0.15 -0.2
FIT   := $(B)/fit
comma := ,
TUBES := $(foreach s,$(SLIPS),$(foreach f,$(FITS),$(FIT)/tube_body_$(s)_$(f).stl $(FIT)/tube_cut_$(s)_$(f).stl))
$(FIT)/tube_%.stl: ../switch_hall/key.scad
	@mkdir -p $(FIT) && echo "  OPENSCAD $@" && set -- $(subst _, ,$*) && \
	$(OPENSCAD) -q -o $@ -D "part=\"tube_$$1\"" -D bush_slip=$$2 -D bush_fit=$$3 -D fit_test=true $<
FIT_LISTS := -D 'slips=[$(subst $(eval) ,$(comma),$(SLIPS))]' -D 'fits=[$(subst $(eval) ,$(comma),$(FITS))]'
$(B)/print_tubes.stl: fit_test.scad hall.scad $(TUBES)
	$(call scad,$<,-D 'part="tubes"' $(FIT_LISTS))
# [2026-12-16] the spring's room: the shroud's gap (shroud_gap) on 4 tubes, 3 caps each with the
# skirt's gap (skirt_gap); the bushing's sizes fixed in the middle of the tubes' (fit_test.scad)
# (the tubes' skirt_gap 0.3, as when the test was drawn: key.scad's 0.7 with the widest shroud makes
# the skirt too wide for the cap; the shroud's top follows it by 3/16, 0.075 lower than at 0.7)
SGAPS := 0.3 0.45 0.6 0.75
KGAPS := 0.3 0.45 0.6
SPR_TUBES := $(foreach g,$(SGAPS),$(FIT)/sprtube_body_$(g).stl $(FIT)/sprtube_cut_$(g).stl)
$(FIT)/sprtube_%.stl: ../switch_hall/key.scad
	@mkdir -p $(FIT) && echo "  OPENSCAD $@" && set -- $(subst _, ,$*) && \
	$(OPENSCAD) -q -o $@ -D "part=\"tube_$$1\"" -D bush_slip=0.35 -D bush_fit=-0.1 -D shroud_gap=$$2 -D skirt_gap=0.3 -D fit_test=true $<
SPR_CAPS := $(foreach g,$(SGAPS),$(foreach k,$(KGAPS),$(FIT)/cap_$(g)_$(k).stl))
$(FIT)/cap_%.stl: ../switch_hall/key.scad
	@mkdir -p $(FIT) && echo "  OPENSCAD $@" && set -- $(subst _, ,$*) && \
	$(OPENSCAD) -q -o $@ -D 'part="cap"' -D shroud_gap=$$1 -D skirt_gap=$$2 \
	  -D "cap_label=\"$$(python3 -c "import sys; g,k=map(float,sys.argv[1:]); s=8+2*g; print('%.2f|%.2f' % (s, s+1.6+2*k))" $$1 $$2)\"" $<
SPR_LISTS := -D 'sgaps=[$(subst $(eval) ,$(comma),$(SGAPS))]' -D 'kgaps=[$(subst $(eval) ,$(comma),$(KGAPS))]'
$(B)/print_springs.stl: fit_test.scad hall.scad $(SPR_TUBES)
	$(call scad,$<,-D 'part="springs"' $(SPR_LISTS))
$(B)/print_caps.stl: fit_test.scad $(SPR_CAPS)
	$(call scad,$<,-D 'part="caps"' $(SPR_LISTS))
$(B)/print_screws_h.stl $(B)/print_screws_v.stl: $(B)/print_%.stl: fit_test.scad
	$(call scad,$<,-D 'part="$*"')
SCREW_PARTS := keyboard keyboard_spacer pillars cover_spacer pads board_spacer
SCREW_STL   := $(addprefix $(B)/print_,$(addsuffix .stl,$(SCREW_PARTS)))
$(SCREW_STL): $(B)/print_%.stl: screw_test.scad
	$(call scad,$<,-D 'part="$*"')
TEST_STL := $(B)/print_tubes.stl $(B)/print_screws_h.stl $(B)/print_screws_v.stl $(SCREW_STL) \
            $(B)/print_springs.stl $(B)/print_caps.stl
test_print: $(B)/test_print.3mf
$(B)/test_print.3mf: plate.py ../common/plate3mf.py $(TEST_STL)
	@echo "  PLATE    $@" && $(PYTHON) plate.py $(B)
test_print_bambu: $(B)/test_print_x2d.3mf
$(B)/test_print_x2d.3mf: ../common/bambu.py $(B)/test_print.3mf
	@$(PYTHON) ../common/bambu.py $(BAMBU) $(B) test_print

# the test print in 3D, as it lies on the plate [2026-12-06] (test_view.py)
test_view: $(B)/test_view3d.html
$(B)/test_view3d.html: test_view3d.html test_view.py plate.py ../common/embed_parts.py ../common/viewer_nav.js $(TEST_STL)
	@echo "  EMBED    $@" && $(PYTHON) test_view.py $(B) $@

clean:
	rm -rf $(B)

.PHONY: all clean key gauge bambu test_print test_print_bambu test_view
.DELETE_ON_ERROR:

-include $(wildcard $(B)/.deps/*.d)
