from pathlib import Path
import csv
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
SECTIONS = {
    "Code to video": [
        ("agents", "Video coding agents", "Programs for visual storytelling, revision, training and efficient execution."),
        ("general", "Code and video synthesis", "Programs that plan motion, build proxy renders or supervise video generators."),
        ("world", "Persistent worlds", "Stateful engines and scene programs for multi-shot, interactive and driving videos."),
        ("flow", "Simulation programs", "Executable descriptions of physical events and dynamic scenes."),
        ("educational", "Educational animation", "Manim, whiteboards, algorithms and worked examples."),
        ("motion", "Motion graphics", "SVG, Lottie, CSS, typography and editable motion representations."),
    ],
    "Tasks and evaluation": [
        ("bench", "Benchmarks and verification", "Generation quality, compliance, animation understanding and provenance."),
        ("inv", "Video to code", "Recovering editable programs, scene geometry and simulations from rendered observations."),
        ("edit", "Programmatic editing", "Editing existing footage, motion or executable visual artifacts."),
        ("data", "Data storytelling", "Chart animation, visual narratives and animated maps."),
        ("paper", "Research and lecture videos", "Figure explanations, presentation timelines and narrated slide systems."),
    ],
    "Graphics for Code2Video": [
        ("cg", "Scene construction", "Blender scripting, procedural geometry, asset reuse and scene editing."),
        ("art", "Animation and effects", "Rig animation, articulation, procedural effects and shot continuity."),
        ("phys", "Physics and dynamics", "Simulation, physical control and deformable representations."),
        ("film", "Film production", "Blocking, cutscenes and virtual production in 3D engines."),
        ("camera", "Camera and composition", "Viewpoints, camera paths, framing and motion preferences."),
        ("shade", "Materials and lighting", "Shader programs, material graphs, lighting design and inverse rendering."),
        ("render", "Generative rendering", "Improving appearance from geometric buffers, proxies and engine output."),
    ],
    "Further reading": [
        ("survey", "Surveys", "Broader reviews of agent workflows and generative rendering."),
    ],
}

def slug(name):
    return name.lower().replace(" ", "-")

def render():
    with (ROOT / "papers.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    categories = {key for entries in SECTIONS.values() for key, _, _ in entries}
    assert {row["category"] for row in rows} == categories
    for field in ("title", "paper"):
        assert len({row[field].casefold() for row in rows}) == len(rows), field
    for row in rows:
        assert re.fullmatch(r"20[0-9]{2}", row["year"])
        assert row["title"].strip() and "|" not in row["title"]
        assert row["paper"] and bool(row["resource"]) == bool(row["kind"])
        assert row["kind"] in ("", "Code", "Eval", "Data", "Repo", "List", "Docs")
        for key in ("paper", "project", "resource"):
            url = row[key]
            if url:
                assert url.startswith("https://") and urlparse(url).hostname and not re.search(r"[\\\s|()]", url), url
    def count(field, kind=None):
        return sum(bool(r[field]) and (kind is None or r["kind"] in kind) for r in rows)

    out = ["# Awesome Code2Video", "",
           "Research on **writing programs to make videos**. Some programs draw the final frames. Others simulate a world, move a camera or give a video model a visual plan.", "",
           f'**{len(rows)} papers** · **{count("project")} project pages** · **{count("resource", {"Code", "Eval"})} code or evaluation links** · [CSV](papers.csv) · [Graphics reading guide](GRAPHICS.md)', "",
           "## Where to start", "",
           "| Goal | Start with | What to inspect |", "| --- | --- | --- |"]
    for task, key, name, detail in [
        ("Animate an explanation", "2510.01174", "Code2Video", "How a storyboard becomes an executable animation"),
        ("Generate motion graphics", "2605.01517", "VAnim", "How sparse SVG updates represent motion"),
        ("Direct a 3D shot", "2612.07890", "CodeV", "How a proxy constrains a video model"),
        ("Improve visual fidelity", "2611.16217", "WorldDraft", "Whether appearance changes preserve the specified world"),
        ("Test physics", "2612.03471", "PhysVideo", "How to compare rendered motion with a simulation"),
        ("Compare coding agents", "2610.28416", "Code2Video-Compass", "How text, image and video inputs change the task"),
    ]:
        r = next(r for r in rows if r["id"] == key)
        out.append(f'| {task} | [{name}]({r["paper"]}) | {detail} |')
    out += ["", "## Browse by topic", "",
            "The first group focuses on generation. The next two include related tasks and graphics methods that can be used independently of a Code2Video system.", ""]
    for label, entries in SECTIONS.items():
        links = []
        for key, title, _ in entries:
            n = sum(r["category"] == key for r in rows)
            links.append(f"[{title}](#{slug(title)}) ({n})")
        out += [f"**{label}**","", " · ".join(links), ""]
    out += ["[Tools](#tools) · [Scope and sources](#scope-and-sources) · [Contributing](#contributing)", "",
            "**Reading the tables**","",
            "The title links to the paper. Year follows the linked paper record. **Project** links to a dedicated author page. **Code** indicates implementation files, **Eval** evaluation or benchmark code, **Data** a dataset, **Docs** documentation, **Repo** a repository without a confirmed implementation and **List** a reading list. A dash means no matching public link was verified in this pass. Code has not been tested.", ""]
    for label, entries in SECTIONS.items():
        out += [f"## {label}", ""]
        for key, title, desc in entries:
            out += [f"### {title}", "", desc, "", "| Year | Paper | Project | Code & resources |", "| --- | --- | --- | --- |"]
            for r in sorted((r for r in rows if r["category"] == key), key=lambda r:(-int(r["year"]),r["title"].casefold())):
                page = f'[Project]({r["project"]})' if r["project"] else "—"
                resource = f'[{r["kind"]}]({r["resource"]})' if r["resource"] else "—"
                out.append(f'| {r["year"]} | [{r["title"]}]({r["paper"]}) | {page} | {resource} |')
            out += ["", "[Back to topics](#browse-by-topic)", ""]
    out += (ROOT / "NOTES.md").read_text(encoding="utf-8").strip().splitlines()
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    dest = ROOT / "README.md"
    content = render()
    if "--check" in sys.argv:
        if content != dest.read_text(encoding="utf-8"):
            raise SystemExit("Run python build.py to refresh README.md")
    else:
        dest.write_bytes(content.encode("utf-8"))
