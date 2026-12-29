# System diorama concept pipeline.
# Run these targets from this directory, or with:
#   make -C projects/system-diorama <target>

PYTHON ?= python3
ROOT := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
PIPELINE := $(ROOT)docs/concepts/pipeline

.DEFAULT_GOAL := help

.PHONY: help serve pipeline rebuild plan photos prompts scene hardware-fit colors

help:
	@echo "System diorama"
	@echo
	@echo "  make serve         Unified Next.js studio (3D, plans, simulator, hardware) at http://127.0.0.1:3000"
	@echo "  make pipeline      Rebuild drawings, photographs, and artist prompts"
	@echo "  make plan          Rebuild plan.svg and front.svg from layout.toml"
	@echo "  make photos        Photograph the sketch model"
	@echo "  make prompts       Write artist prompts"
	@echo "  make hardware-fit  Check clearances and render hollow-plinth hardware views"
	@echo "  make scene         Print the current 3D scene as JSON"
	@echo "  make colors        Regenerate print/preview_colors.json from cad/printable/palette.py"
	@echo
	@echo "Stop the live server when you finish."

serve:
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
