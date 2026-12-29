# Builds the bass from its sources into ../build/bass/: case (hand plate and
# housing), covers, the keys and the boards, and the 3D view view3d.html. Only
# what changed is rebuilt.
#   make        everything (and the key's parts it needs)
#   make clean  deletes ../build/bass/
# The key's parts come from ../switch_hall/ (built there into ../build/switch_hall/), the
# board's data from ../hall_pcb/bass/board.scad.

OPENSCAD ?= openscad
PYTHON   ?= python3
B        := ../build/bass
KEY      := ../build/switch_hall

scad = @mkdir -p $(B)/.deps && echo "  OPENSCAD $@" && \
       $(OPENSCAD) -q -o $@ -d $(B)/.deps/$(notdir $@).d $(2) $(1)

KEY_STL   := $(addprefix $(KEY)/,$(foreach r,0 1,$(foreach p,cap plunger magnet oring stop,bass$(r)_$(p).stl bass$(r)_$(p)_down.stl) bass$(r)_tube_body.stl bass$(r)_tube_cut.stl))

# the wires one colour each, for the 3D views [2026-11-26] (elec.scad, ../common/strands.scad)
WIRE_COLS := red black blue yellow green white purple
WIRE_STL  := $(foreach c,$(WIRE_COLS),$(B)/wires_$(c).stl)

all: $(B)/strap.stl $(B)/elec.stl $(B)/wires.stl $(WIRE_STL) $(B)/case.stl $(B)/cover.stl $(B)/back_cover.stl $(B)/cover_screws.stl $(B)/battery.stl $(B)/keys.stl $(B)/boards.stl $(B)/discant_link.stl $(B)/latch_rod.stl $(B)/lever.stl $(B)/stop_screws.stl $(B)/contact_pins.stl $(B)/view3d.html

$(B)/back_cover.stl: case.scad layout.scad elec.scad
	$(call scad,$<,-D 'part="back_cover"')
$(B)/cover_screws.stl: case.scad layout.scad
	$(call scad,$<,-D 'part="cover_screws"')
$(B)/battery.stl: case.scad layout.scad
	$(call scad,$<,-D 'part="battery"')

# the discant's side of the gauges (plates, pins, outer holders), for checks and the page
$(B)/discant_link.stl: link.scad layout.scad ../discant/gauge_link.scad
	$(call scad,$<,-D 'part="discant"')

# the latches' rod and the contacts' spring pins, stock parts, for the pages
$(B)/latch_rod.stl: link.scad layout.scad ../discant/gauge_link.scad ../strain_gauge/inner_holder.scad
	$(call scad,$<,-D 'part="rod"')
$(B)/contact_pins.stl: link.scad layout.scad ../discant/gauge_link.scad
	$(call scad,$<,-D 'part="pins"')
# the overload stops' four grub screws as set, for the guide [2026-12-29: had no rule]
$(B)/stop_screws.stl: link.scad layout.scad ../discant/gauge_link.scad ../strain_gauge/inner_holder.scad
	$(call scad,$<,-D 'part="stops"')
# the cam lever on the inner holders, locked [2026-11-25]
$(B)/lever.stl: link.scad layout.scad ../discant/gauge_link.scad ../strain_gauge/inner_holder.scad
	$(call scad,$<,-D 'part="lever"')

$(B)/case.stl $(B)/cover.stl: $(B)/%.stl: %.scad layout.scad
	$(call scad,$<)
# the case carries the gauges' mount and the stored discant's socket (link.scad)
$(B)/elec.stl: elec.scad layout.scad
	$(call scad,$<)
$(B)/strap.stl: case.scad layout.scad
	$(call scad,$<,-D 'part="strap"')
$(B)/wires.stl: elec.scad layout.scad
	$(call scad,$<,-D 'part="wires"')
$(WIRE_STL): $(B)/wires_%.stl: elec.scad layout.scad ../common/strands.scad
	$(call scad,$<,-D 'part="wires"' -D '$$wire_color="$*"')
$(B)/case.stl $(B)/battery.stl $(B)/elec.stl: elec.scad
GAUGE_DEPS := link.scad ../discant/gauge_link.scad $(addprefix ../build/strain_gauge/,inner_holder.stl inner_holder_detent.stl outer_holder.stl strain_gauge_plate.stl)
$(B)/case.stl $(B)/battery.stl $(B)/elec.stl $(B)/wires.stl $(WIRE_STL) $(B)/back_cover.stl: $(GAUGE_DEPS)
$(B)/discant_link.stl: $(GAUGE_DEPS)


$(B)/keys.stl: keys.scad layout.scad $(KEY_STL)
	$(call scad,$<)
$(B)/keys_static.stl: keys.scad layout.scad $(KEY_STL)
	$(call scad,$<,-D 'part="static"')
$(B)/boards.stl: array.scad layout.scad
	$(call scad,$<)
$(B)/connectors.stl: array.scad layout.scad
	$(call scad,$<,-D 'part="connectors"')
$(B)/case.stl $(B)/cover.stl $(B)/keys.stl: $(KEY_STL)
$(KEY_STL): key ;
key:
	@$(MAKE) --no-print-directory -C ../switch_hall

VIEW_PARTS := CASE_TRIS=$(B)/case.stl COVER_TRIS=$(B)/cover.stl BOARDS_TRIS=$(B)/boards.stl \
               CONN_TRIS=$(B)/connectors.stl ELEC_TRIS=$(B)/elec.stl $(foreach c,$(WIRE_COLS),W_$(c)=$(B)/wires_$(c).stl) STRAP_TRIS=$(B)/strap.stl \
               $(foreach r,0 1,$(foreach p,CAP PLUNGER MAGNET ORING STOP,$(p)$(r)_TRIS=$(KEY)/bass$(r)_$(shell echo $(p) | tr A-Z a-z).stl)) \
               LINK_TRIS=$(B)/discant_link.stl ROD_TRIS=$(B)/latch_rod.stl LEVER_TRIS=$(B)/lever.stl PINS_TRIS=$(B)/contact_pins.stl LID_TRIS=$(B)/back_cover.stl CSCREW_TRIS=$(B)/cover_screws.stl BATTERY_TRIS=$(B)/battery.stl
$(B)/view3d.html: view3d.html ../common/embed_parts.py ../common/viewer_nav.js $(B)/case.stl $(B)/cover.stl $(B)/boards.stl \
                 $(B)/connectors.stl $(B)/elec.stl $(WIRE_STL) $(B)/strap.stl $(B)/discant_link.stl $(B)/latch_rod.stl $(B)/lever.stl $(B)/contact_pins.stl $(B)/back_cover.stl $(B)/cover_screws.stl $(B)/battery.stl $(KEY_STL)
	@echo "  EMBED    $@"
	@$(PYTHON) ../common/embed_parts.py $< $@ $(VIEW_PARTS)

clean:
	rm -rf $(B)

-include $(wildcard $(B)/.deps/*.d)
.PHONY: all clean key
