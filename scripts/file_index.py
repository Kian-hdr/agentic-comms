"""Build the agent catalog from tracked public paths or an exact bundle inventory."""
import argparse
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CATALOG = "FILE_INDEX.md"
RASTER_IMAGES = {".webp", ".png", ".jpg", ".jpeg", ".gif"}
SECTIONS = (
    "Guides and instructions", "Rules and examples", "Editable diagrams",
    "Illustrations", "Implementation and tests", "Repository files",
)


def tracked_files(root):
    listing = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=root)
    return [Path(os.fsdecode(name)) for name in listing.split(b"\0") if name]


def describe(root, file, image_captions):
    path = root / file
    if file.name == CATALOG:
        return SECTIONS[0], "Complete file catalog for this copy."
    if file.suffix == ".md":
        body = path.read_text(encoding="utf-8")
        heading = re.search(r"^#{1,6}\s+(.+)$", body, re.M)
        return SECTIONS[0], heading[1] if heading else ""
    if file.suffix == ".mmd":
        return SECTIONS[2], image_captions[file]
    if file.suffix == ".svg":
        svg = ElementTree.parse(path).getroot()
        for tag in ("desc", "title", "text"):
            label = svg.find(".//{*}" + tag)
            if label is not None and "".join(label.itertext()).strip():
                return SECTIONS[3], " ".join("".join(label.itertext()).split())
        raise ValueError(f"Add an accessible description to {file}")
    if file.suffix.lower() in RASTER_IMAGES:
        if file not in image_captions:
            raise ValueError(f"Add a Markdown image caption for {file}")
        return SECTIONS[3], image_captions[file]
    if file.parts[0] in {"policies", "sandbox"} and file.suffix == ".json":
        return SECTIONS[1], "Machine-readable JSON"
    if file.suffix in {".py", ".mjs", ".cjs"}:
        return SECTIONS[4], ""
    return SECTIONS[5], ""


def build(root, paths):
    files = sorted(set(paths) | {Path(CATALOG)})
    captions = {}
    groups = defaultdict(list)
    for file in files:
        path = root / file
        if path.is_symlink() or path.resolve().parent != path.parent or not path.is_relative_to(root):
            raise ValueError(f"Index entries must be ordinary files within the project: {file}")
        if file.name != CATALOG and not path.is_file():
            raise ValueError(f"Missing index entry: {file}")
        if file.suffix == ".md" and file.name != CATALOG:
            body = path.read_text(encoding="utf-8")
            for caption, target in re.findall(
                r"^([^\n]+)\n\n```mermaid\n.*?^```\n\n\[Editable source\]\(([^)]+\.mmd)\)",
                body, re.M | re.S,
            ):
                source = (path.parent / target).resolve().relative_to(root)
                captions[source] = caption
            for alt, target in re.findall(r"!\[([^\]]+)\]\(([^)]+)\)", body):
                if Path(target).suffix.lower() in RASTER_IMAGES:
                    target_path = (path.parent / target).resolve()
                    if target_path.is_relative_to(root):
                        captions[target_path.relative_to(root)] = alt
    for file in files:
        group, summary = describe(root, file, captions)
        label = file.as_posix()
        link = f"- [{label}]({quote(label, safe='/')})"
        groups[group].append(link + (" · " + summary if summary else ""))
    sections = ["### File index\n\nEvery listed path is relative to this file. "
                "Read Markdown for explanations, JSON for rules and fixtures, and Mermaid source for diagram labels and connections. "
                "Image descriptions below give text-only readers the subject of each illustration."]
    sections.extend("### " + name + "\n\n" + "\n".join(groups[name])
                    for name in SECTIONS if groups[name])
    return "\n\n---\n\n".join(sections) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail when the tracked catalog is stale.")
    args = parser.parse_args()
    output = build(ROOT, tracked_files(ROOT))
    target = ROOT / CATALOG
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != output:
            raise SystemExit("File index is stale. Stage new paths, then run python3 scripts/file_index.py.")
    else:
        target.write_text(output, encoding="utf-8")
