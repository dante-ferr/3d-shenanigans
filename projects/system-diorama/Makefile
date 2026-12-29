# System diorama concept pipeline.
# Run these targets from this directory, or with:
#   make -C projects/system-diorama <target>

PYTHON ?= python3
ROOT := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
PIPELINE := $(ROOT)docs/concepts/pipeline

.DEFAULT_GOAL := help

.PHONY: help dev serve pipeline rebuild plan photos prompts scene hardware-fit colors stl plates check build

help:
	@echo "System diorama"
	@echo
	@echo "  make build         Rebuild every generated artifact, then run the print checks"
	@echo "  make dev           Unified Next.js studio at http://127.0.0.1:3000"
	@echo "  make serve         Alias for make dev"
	@echo
	@echo "  make pipeline      Rebuild drawings, photographs, and artist prompts"
	@echo "  make plan          Rebuild plan.svg and front.svg from layout.toml"
	@echo "  make photos        Photograph the sketch model"
	@echo "  make prompts       Write artist prompts"
	@echo "  make hardware-fit  Check clearances and render hollow-plinth hardware views"
	@echo "  make scene         Print the current 3D scene as JSON"
	@echo
	@echo "  make stl           Rebuild print/*.stl and painted preview PNGs"
	@echo "  make colors        Regenerate print/preview_colors.json from cad/printable/palette.py"
	@echo "  make plates        Rebuild .3mf plates, print_plan.json, TESTING.md, and print totals"
	@echo "  make check         Run printability, label, hardware-fit, and overlay checks"
	@echo
	@echo "Stop the live server when you finish."

dev serve:
	pnpm --dir $(ROOT)web dev

pipeline rebuild:
	$(PYTHON) $(PIPELINE)/run_pipeline.py

plan:
	$(PYTHON) $(PIPELINE)/make_plan.py

photos:
	$(PYTHON) $(PIPELINE)/photograph.py

prompts:
	$(PYTHON) $(PIPELINE)/artist_prompt.py

hardware-fit:
	$(PYTHON) $(PIPELINE)/hardware_fit.py

scene:
	@cd $(ROOT)cad && $(PYTHON) model.py

colors:
	@cd $(ROOT) && $(if $(PALETTE),DIORAMA_PALETTE=$(PALETTE) ,)$(PYTHON) -c "from cad.printable.palette import _SELECTED_NAME, generate_preview_colors_json; p = generate_preview_colors_json(); print(f'[{_SELECTED_NAME}] {p}')"

stl:
	@cd $(ROOT) && $(PYTHON) cad/printable/build.py --previews

plates:
	@cd $(ROOT) && $(PYTHON) cad/printable/prepare_plates.py

check:
	@cd $(ROOT) && $(PYTHON) cad/printable/validate_printability.py
	@cd $(ROOT) && $(PYTHON) cad/printable/validate_overlay.py

build: pipeline hardware-fit stl plates check
