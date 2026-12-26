# System diorama

Read [README.md](README.md) and [docs/status.md](docs/status.md) before
changing this project. Keep locked decisions and proposals separate. Live
concept images live in `docs/concepts/current/`, sorted into `drawings/`,
`photos/`, `sketches/`, `style/`, and `prompts/`. Scripts live in
`docs/concepts/pipeline/`. Old views live in `docs/concepts/archive/`, which
Git ignores.

The object is a sculpture first. Hide the motor, belt, board, and cables in the
plinth. The visible live parts are the display, the load lantern, the clock,
the vintage car, the lighting, and the apron marker.

Follow [layout.toml](layout.toml) for placement and sizes.
Follow [docs/rules.md](docs/rules.md) and [docs/theme.md](docs/theme.md).
`cad/model.py` is the only 3D source. Plan and front drawings read that same
layout and the poses in `cad/model.py`.
Keep surfaces printable on a 0.4 mm nozzle. The sketch 3D model shows large
masses only. Its colors are identification labels. The artist chooses the
finished colors and fine detail. Restyle each view from the previous sketch
so the finish stays the same.

From this project folder, rebuild concept views with `make pipeline`.
Serve the live model with `make serve`. That server also keeps
`docs/concepts/current/drawings/plan.svg` current. Stop the server when
you finish. Run `make help` for the other targets. The artist restyles a
sketch photograph. Do not invent a new layout in the sketch.

Sidewalks wrap both exit junctions and stop at the road edge. After a
layout or sidewalk change, rebuild the plan and photographs, then check
the left junction and the front-right junction. The current sketches are
older than the latest photographs.

Printer: Bambu Lab A1 mini, 0.4 mm nozzle. Do not invent other hardware specs.
