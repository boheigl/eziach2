# Builds the key assembly tools into ../build/tools/ (tools.scad, spec.md):
# print_<part>.stl as printed, plate.3mf arranged on the Bambu Lab X2D's plate.
#   make        everything
#   make bambu  plate_x2d.3mf, a sliced Bambu Studio project (../key_proto/bambu.py)
#   make clean  deletes ../build/tools/

OPENSCAD ?= openscad
B     := ../build/tools
PARTS := $(foreach p,pusher anvil collar_pusher magnet_tray rod_base rod_guide,$(B)/print_$(p).stl)
BAMBU ?= $(firstword $(wildcard $(HOME)/Applications/BambuStudio.AppImage $(HOME)/.local/bin/bambu-studio) flatpak)

all: $(B)/plate.3mf

$(PARTS): $(B)/print_%.stl: tools.scad ../switch_hall/key.scad
	@mkdir -p $(B) && echo "  OPENSCAD $@" && $(OPENSCAD) -q -o $@ -D 'part="$*"' $<
$(B)/plate.3mf: plate.py ../key_proto/plate.py $(PARTS)
	@echo "  PLATE    $@" && python3 plate.py $(B)

bambu: $(B)/plate_x2d.3mf
$(B)/plate_x2d.3mf: ../key_proto/bambu.py $(B)/plate.3mf
	@python3 ../key_proto/bambu.py $(BAMBU) $(B) plate

clean:
	rm -rf $(B)

.PHONY: all bambu clean
.DELETE_ON_ERROR:
