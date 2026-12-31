# The real instrument's print plates for the Bambu Lab X2D, into ../build/print/<plate>/ (spec.md).
#   make             every plate as <plate>.3mf, for any slicer
#   make -j6 bambu   and sliced, as <plate>_x2d.3mf (needs Bambu Studio, ../common/bambu.py)
#   make clean       deletes ../build/print/
# The parts are built in ../discant/, ../bass/ and ../switch_hall/ first, if they changed.

OPENSCAD ?= openscad
PYTHON   ?= python3
B        := ../build/print
PLATES   := discant_cover discant_housing discant_keys bass_case bass_covers bass_keys
BAMBU ?= $(firstword $(wildcard $(HOME)/Applications/BambuStudio.AppImage $(HOME)/.local/bin/bambu-studio) flatpak)

all:   $(foreach p,$(PLATES),$(B)/$(p)/$(p).3mf)
bambu: $(foreach p,$(PLATES),$(B)/$(p)/$(p)_x2d.3mf)

DISCANT := $(addprefix ../build/discant/,housing.stl cover.stl print_lever.stl)
BASS    := $(addprefix ../build/bass/,case.stl cover.stl back_cover.stl)
KEYS    := $(addprefix ../build/switch_hall/,cap.stl bass0_cap.stl)
$(DISCANT) $(BASS) $(KEYS): parts ;
# one after the other: both build ../switch_hall/ and ../strain_gauge/
parts:
	@$(MAKE) --no-print-directory -C ../switch_hall
	@$(MAKE) --no-print-directory -C ../discant $(DISCANT)
	@$(MAKE) --no-print-directory -C ../bass $(BASS)

scad = @mkdir -p $(B) && echo "  OPENSCAD $@" && $(OPENSCAD) -q --export-format binstl -o $@ $(2) $(1)

$(B)/collar.stl: ../switch_hall/key.scad
	$(call scad,$<,-D 'part="collar"')
$(B)/collar_long.stl: ../switch_hall/key.scad
	$(call scad,$<,-D 'part="collar"' -D board_tilt=0 -D riser=10)

$(B)/print_%_support.stl: print.scad
	$(call scad,$<,-D 'part="$*"' -D support=true)
$(B)/print_%.stl: print.scad
	$(call scad,$<,-D 'part="$*"')
$(B)/print_discant_cover.stl $(B)/print_discant_cover_support.stl: ../build/discant/cover.stl
$(B)/print_discant_housing.stl: ../build/discant/housing.stl
$(B)/print_lever.stl:           ../build/discant/print_lever.stl
$(B)/print_bass_case.stl:       ../build/bass/case.stl
$(B)/print_bass_cover.stl:      ../build/bass/cover.stl
$(B)/print_bass_back_cover.stl: ../build/bass/back_cover.stl
$(B)/print_cap.stl:             ../build/switch_hall/cap.stl
$(B)/print_bass_cap.stl:        ../build/switch_hall/bass0_cap.stl
$(B)/print_collar.stl:          $(B)/collar.stl
$(B)/print_collar_long.stl:     $(B)/collar_long.stl

p = $(addprefix $(B)/print_,$(addsuffix .stl,$(1)))
$(B)/discant_cover/discant_cover.3mf:     $(call p,discant_cover discant_cover_support)
$(B)/discant_housing/discant_housing.3mf: $(call p,discant_housing discant_housing_support)
$(B)/discant_keys/discant_keys.3mf:       $(call p,cap collar)
$(B)/bass_case/bass_case.3mf:             $(call p,bass_case bass_case_support)
$(B)/bass_covers/bass_covers.3mf:         $(call p,bass_cover bass_back_cover lever)
$(B)/bass_keys/bass_keys.3mf:             $(call p,bass_cap collar collar_long)

$(foreach p,$(PLATES),$(B)/$(p)/$(p).3mf): plate.py ../common/plate3mf.py
	@echo "  PLATE    $@" && $(PYTHON) plate.py $(B) $(basename $(notdir $@))

# each plate in its own folder: Bambu Studio's work files do not meet, so they can run side by side
%_x2d.3mf: %.3mf ../common/bambu.py
	@$(PYTHON) ../common/bambu.py $(BAMBU) $(dir $@) $(notdir $*)

clean:
	rm -rf $(B)

.PHONY: all bambu parts clean
.SECONDARY:
.DELETE_ON_ERROR:
