# Concept art

Live views sit in [current/](current/). Scripts sit in [pipeline/](pipeline/).
Older views sit in a local `archive/` folder. Git ignores that folder.

## Current views

| File | View |
| --- | --- |
| [current/drawings/plan.png](current/drawings/plan.png) | Top-down plan, 8 px = 1 mm |
| [current/drawings/front.png](current/drawings/front.png) | Front elevation |
| [current/photos/photo-front-right.png](current/photos/photo-front-right.png) | Sketch photograph, front-right |
| [current/photos/photo-front-left.png](current/photos/photo-front-left.png) | Sketch photograph, front-left |
| [current/photos/photo-front.png](current/photos/photo-front.png) | Sketch photograph, front |
| [current/sketches/sketch-front-right.png](current/sketches/sketch-front-right.png) | Artist restyle, front-right |
| [current/sketches/sketch-front-left.png](current/sketches/sketch-front-left.png) | Artist restyle, front-left |
| [current/sketches/sketch-front.png](current/sketches/sketch-front.png) | Artist restyle, front |
| [current/style/style-front-right.png](current/style/style-front-right.png) | Previous front-right sketch, used as the style reference |
| [current/style/style-front-left.png](current/style/style-front-left.png) | Previous front-left sketch, used as the style reference |
| [current/style/style-front.png](current/style/style-front.png) | Previous front sketch, used as the style reference |
| [current/prompts/artist-front-right.md](current/prompts/artist-front-right.md) | Artist prompt, front-right |
| [current/prompts/artist-front-left.md](current/prompts/artist-front-left.md) | Artist prompt, front-left |
| [current/prompts/artist-front.md](current/prompts/artist-front.md) | Artist prompt, front |

`cad/model.py` is the only 3D source. Photographs and the live viewer both
read that model. `layout.toml` is the only placement source. The plan and
front drawings read that file and the poses in `cad/model.py`. The live
server rewrites `current/drawings/plan.svg` and `current/drawings/front.svg`
from those sources.

The plan draws sidewalks first, then roads. The roads carve the openings,
and the leftover sidewalk wraps each exit junction. Current drawings,
photographs, and prompts match the model. The sketches in `current/sketches/`
are older than those photographs.

## Rebuild

```bash
make pipeline
```

Run this from `projects/system-diorama`. It rebuilds the plan, the color-coded
photographs, and the artist prompts. It copies the current sketches to
`style/style-*.png` first, so the next restyle can keep the same finish. The
plan and front drawings also rebuild on their own while the live server is
running.

The artist restyles each photograph from the matching prompt and style
reference. See [artist.md](artist.md).

## Live view

```bash
make serve
```

Open `http://127.0.0.1:8765`. The page reloads the model and the plan when
`layout.toml` changes. Stop the server when you finish. Run these commands
from `projects/system-diorama`.

Handoff notes: [../status.md](../status.md).
