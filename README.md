# SVG Logo Creator

A canvas-based SVG editor with project save/load and SVG export.

## SVG format

SVG (Scalable Vector Graphics) uses XML to describe 2D graphics. Supported shapes: `rect`, `circle`, `text`.

## API

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/project` | Create new project |
| GET | `/api/project/{name}` | Load project |
| PUT | `/api/project/{name}` | Update project shapes |
| GET | `/api/project/{name}/export` | Export as SVG string |

## Local development

```bash
pip install fastapi uvicorn
uvicorn backend.main:app --reload
```
