PROJECT ?= system-diorama
DIR := projects/$(PROJECT)

.DEFAULT_GOAL := help
.PHONY: help env dev serve build pipeline plan photos prompts hardware-fit scene stl plates check colors

help:
	@echo "3d-shenanigans (PROJECT=$(PROJECT))"
	@echo
	@echo "  make build         Rebuild every generated artifact, then run the print checks"
	@echo "  make env           Create or update the uv Python environment"
	@echo "  make dev           Start the unified Next.js studio (http://127.0.0.1:3000)"
	@echo "  make serve         Alias for make dev"
	@echo "  make pipeline      Rebuild drawings, photographs, and artist prompts"
	@echo "  make plan          Rebuild plan.svg and front.svg"
	@echo "  make photos        Photograph the 3D sketch model"
	@echo "  make hardware-fit  Check clearances and render hollow-plinth hardware views"
	@echo "  make scene         Print the current 3D scene as JSON"
	@echo "  make stl           Rebuild print/*.stl and painted preview PNGs"
	@echo "  make plates        Rebuild .3mf plates, print_plan.json, TESTING.md, and print totals"
	@echo "  make check         Run printability, label, hardware-fit, and overlay checks"

env:
	@$(MAKE) -C $(DIR) env

dev serve:
	@$(MAKE) -C $(DIR) serve

build pipeline plan photos prompts hardware-fit scene stl plates check colors:
	@$(MAKE) -C $(DIR) $@

