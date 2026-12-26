# System diorama

Read [README.md](README.md) before changing this project. Keep locked decisions
and proposals separate. Live concept images live in `docs/concepts/current/`.
Scripts live in `docs/concepts/pipeline/`. Old views live in
`docs/concepts/archive/`.

The object is a sculpture first. Hide the motor, belt, board, and cables in the
plinth. The visible live parts are the display, the vintage car, and the
lighting.

Follow [layout.toml](layout.toml) for placement and sizes.
Follow [docs/rules.md](docs/rules.md) and [docs/theme.md](docs/theme.md).
`cad/model.py` is the only 3D source.
Keep surfaces printable on a 0.4 mm nozzle: clean baroque masses, subtle
cyber grooves, dark tones, no filigree.

Rebuild concept views with `python3 docs/concepts/pipeline/run_pipeline.py`.
Serve the live model with `python3 docs/concepts/pipeline/serve.py`.
The artist restyles a sketch photograph. Do not invent a new layout in the
sketch.

Printer: Bambu Lab A1 mini, 0.4 mm nozzle. Do not invent other hardware specs.
