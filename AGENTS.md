# Agent guide

This repository is the workshop for 3D-printing projects. Use it to discuss
designs with agents, keep decisions and measurements, and store the files those
projects need: CAD sources, printables, firmware, drivers, electronics notes,
and reference material.

Some projects mix printed parts with electronics and host software. Keep those
parts together under the project they belong to.

## Scope

- Printer: Bambu Lab A1 mini. Build volume 180 × 180 × 180 mm. Chassis
  347 × 315 × 365 mm. Nozzle: 0.4 mm. Slicer and materials are still
  unrecorded. Do not invent other hardware specs.
- Prefer parametric or otherwise editable sources (for example OpenSCAD, CAD,
  or scripts) over one-off exported meshes when the design is still moving.
- Keep generated artifacts such as G-code, sliced plates, and firmware binaries
  out of the way unless a project needs them as a recorded snapshot.
- Related systems stay in their own repositories. Link them. Do not copy Voluta
  or other host configs into this tree. Voluta lives at `~/voluta`.
- Never display `.env` contents or secret values, and never commit `.env`. When
  changing `.env.example` keys, sync `.env` in the same change with a key-only
  script: append missing keys with empty values, preserve existing values and
  extra keys, and never copy sample values. Report key names only.

## Layout

Put each project in its own folder:

```text
projects/<name>/
  README.md          current intent, constraints, and open questions
  AGENTS.md          project-specific instructions, if needed
  cad/               editable sources
  print/             exported meshes and print notes
  firmware/          microcontroller code
  driver/            host software that talks to the object
  electronics/       wiring, BOM, and board notes
  docs/              decisions, measurements, concept art, and experiment notes
```

Create a project folder when work on that project starts. Keep this file
limited to repository-wide instructions. Read the project's `README.md` and
`AGENTS.md` before changing that project.

## How to work

- Separate locked decisions from proposals. A sketch in chat is not a decision
  until it is written down as accepted.
- Design for the real printer, desk, noise, power, and assembly limits.
- For kinetic or electronic pieces, hide the mechanism when the object is meant
  to read as a sculpture, and keep motion as quiet as the design allows.
- Use Conventional Commits: `<type>[optional scope][!]: <description>`.
- Python CAD scripts need Python 3.11 or newer and NumPy. `make env` creates
  the uv environment in `.venv`. `make build` and the other Python targets run
  `uv sync` first, then use that interpreter. OpenSCAD, Blender, `rsvg-convert`,
  and the Next.js studio stay outside that environment. Blender scripts run
  under Blender's own Python.

## Projects

- [projects/system-diorama](projects/system-diorama/README.md): desk diorama of
  this machine.
