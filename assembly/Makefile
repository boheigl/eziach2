# Discant and bass together: the discant's parts moved into the bass's frame
# (assembly.scad), the 3D view view3d.html. Builds discant/ and bass/ first.
#   make        everything, the bring-up plan build/assembly/bringup.html, and the assembly guide build/assembly/guide.html (guide/guide.py:
#               steps.md and pictures rendered from the built parts; only changed pictures
#               are rendered again)
#   make clean  deletes ../build/assembly/
#   make promo  the promo video, ../build/assembly/eziach_promo.webm and .mp4 (video/promo.py;
#               about an hour, not part of all; needs the parts built)

OPENSCAD ?= openscad
PYTHON   ?= python3
B  := ../build/assembly
BB := ../build/bass

D_COLS := red black blue yellow green
B_COLS := red black blue yellow green white purple
PIECES := $(addprefix $(B)/,d_housing.stl d_cover.stl d_boards.stl d_parts.stl d_cables.stl \
                           keys_bass.stl keys_discant.stl store_discant.stl $(foreach c,$(D_COLS),d_wires_$(c).stl))

all: $(B)/view3d.html $(B)/guide.html $(B)/bringup.html

# the function tests of the bare boards (bringup.md), as a page with check boxes
$(B)/bringup.html: bringup.md bringup_page.py
	@mkdir -p $(B) && echo "  PAGE     $@" && python3 bringup_page.py $< $@

# the discant's pieces come in as its built STLs
D_STL := $(wildcard ../build/discant/*.stl)
# layout.scad includes the bass board's data: when it changes, the discant's place in
# the bass changes too [2026-12-06: the pieces stayed stale]
$(PIECES): $(B)/%.stl: assembly.scad ../bass/link.scad ../bass/layout.scad ../hall_pcb/bass/board.scad $(D_STL) | parts
	@mkdir -p $(B) && echo "  OPENSCAD $@" && $(OPENSCAD) -q -o $@ -D 'part="$*"' $<

parts:
	@$(MAKE) --no-print-directory -C ../discant
	@$(MAKE) --no-print-directory -C ../bass

VIEW_PARTS := B_CASE=$(BB)/case.stl B_LID=$(BB)/back_cover.stl B_CSCREW=$(BB)/cover_screws.stl B_BAT=$(BB)/battery.stl B_COVER=$(BB)/cover.stl B_BOARD=$(BB)/boards.stl B_CONN=$(BB)/connectors.stl B_ELEC=$(BB)/elec.stl $(foreach c,$(B_COLS),B_W_$(c)=$(BB)/wires_$(c).stl) B_STRAP=$(BB)/strap.stl B_ROD=$(BB)/latch_rod.stl B_LEVER=$(BB)/lever.stl B_PINS=$(BB)/contact_pins.stl \
               D_HOUSING=$(B)/d_housing.stl D_COVER=$(B)/d_cover.stl D_BOARDS=$(B)/d_boards.stl D_PARTS=$(B)/d_parts.stl \
               D_CABLES=$(B)/d_cables.stl $(foreach c,$(D_COLS),D_W_$(c)=$(B)/d_wires_$(c).stl) \
               KEYS_B=$(B)/keys_bass.stl KEYS_D=$(B)/keys_discant.stl
BASS_STL := $(addprefix $(BB)/,case.stl back_cover.stl cover_screws.stl battery.stl cover.stl boards.stl connectors.stl elec.stl wires.stl $(foreach c,$(B_COLS),wires_$(c).stl) strap.stl latch_rod.stl lever.stl stop_screws.stl contact_pins.stl)
$(BASS_STL): parts ;
$(B)/view3d.html: view3d.html ../common/embed_parts.py ../common/viewer_nav.js $(PIECES) $(BASS_STL)
	@echo "  EMBED    $@"
	@$(PYTHON) ../common/embed_parts.py $< $@ $(VIEW_PARTS)

# the guide: rendered from the built parts (bass, discant, assembly, the key) and the sources'
# modules its views name; guide.py caches each picture by what goes into it
$(B)/guide.html: guide/guide.py guide/steps.md guide/page.html $(PIECES) $(BASS_STL) $(D_STL) $(wildcard ../switch_hall/*.scad ../bass/*.scad ../discant/*.scad ../common/*.scad)
	@echo "  GUIDE    $@"
	@$(PYTHON) guide/guide.py $@
guide: $(B)/guide.html

promo: $(PIECES) $(BASS_STL) $(BB)/discant_link.stl video/promo.py video/promo.scad video/frames.scad
	$(PYTHON) video/promo.py $(B)/eziach_promo.webm

clean:
	rm -rf $(B)
.PHONY: all clean parts promo guide
