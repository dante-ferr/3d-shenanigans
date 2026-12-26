# Concept art

Live views sit in [current/](current/). Scripts sit in [pipeline/](pipeline/).
Older views sit in [archive/](archive/).

## Current views

| File | View |
| --- | --- |
| [current/plan.png](current/plan.png) | Top-down plan, 8 px = 1 mm |
| [current/front.png](current/front.png) | Front elevation |
| [current/photo-front-right.png](current/photo-front-right.png) | Sketch photograph, front-right |
| [current/photo-front-left.png](current/photo-front-left.png) | Sketch photograph, front-left |
| [current/photo-front.png](current/photo-front.png) | Sketch photograph, front |
| [current/sketch-front-right.png](current/sketch-front-right.png) | Artist restyle, front-right |
| [current/sketch-front-left.png](current/sketch-front-left.png) | Artist restyle, front-left |
| [current/sketch-front.png](current/sketch-front.png) | Artist restyle, front |

`cad/model.py` is the only 3D source. Photographs and the live viewer both
read that model.

## Rebuild

```bash
python3 docs/concepts/pipeline/run_pipeline.py
```

## Live view

```bash
python3 docs/concepts/pipeline/serve.py
```

Open `http://127.0.0.1:8765`. The page reloads the model when `layout.toml`
changes.
