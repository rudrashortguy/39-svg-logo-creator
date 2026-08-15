from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="SVG Logo Creator")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class Shape(BaseModel):
    type: str  # rect, circle, text
    x: float = 0
    y: float = 0
    width: float | None = None
    height: float | None = None
    r: float | None = None  # radius for circle
    text: str | None = None
    fill: str = "#000000"
    stroke: str | None = None
    stroke_width: float = 1


class Project(BaseModel):
    width: int = 500
    height: int = 500
    shapes: list[Shape] = []


def render_svg(proj: Project) -> str:
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{proj.width}" height="{proj.height}" viewBox="0 0 {proj.width} {proj.height}">']

    for s in proj.shapes:
        attrs = f'fill="{s.fill}"'
        if s.stroke:
            attrs += f' stroke="{s.stroke}" stroke-width="{s.stroke_width}"'

        if s.type == "rect":
            w = s.width or 50
            h = s.height or 50
            parts.append(f'  <rect x="{s.x}" y="{s.y}" width="{w}" height="{h}" {attrs}/>')
        elif s.type == "circle":
            r = s.r or 25
            parts.append(f'  <circle cx="{s.x}" cy="{s.y}" r="{r}" {attrs}/>')
        elif s.type == "text":
            t = s.text or ""
            parts.append(f'  <text x="{s.x}" y="{s.y}" {attrs} font-family="sans-serif" font-size="16">{t}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


projects: dict[str, Project] = {}


@app.post("/api/project")
def save_project(name: str = "default", width: int = 500, height: int = 500) -> Project:
    proj = Project(width=width, height=height)
    projects[name] = proj
    return proj


@app.get("/api/project/{name}")
def load_project(name: str) -> Project:
    proj = projects.get(name)
    if not proj:
        raise HTTPException(404, "Project not found")
    return proj


@app.put("/api/project/{name}")
def update_project(name: str, proj: Project) -> Project:
    projects[name] = proj
    return proj


@app.get("/api/project/{name}/export")
def export_svg(name: str) -> str:
    proj = projects.get(name)
    if not proj:
        raise HTTPException(404, "Project not found")
    return render_svg(proj)
