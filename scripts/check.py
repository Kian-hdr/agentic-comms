"""Check docs, installation and sample policies using only local files."""
import json
import re
import tempfile
from pathlib import Path
from subprocess import run
from urllib.parse import unquote

from install_memory import ROOT, install


def check_sections(document, body):
    """Match the README divider convention without parsing examples as headings."""
    rows = body.splitlines()
    fence = None
    front_matter = body.startswith("---\n")
    title = False
    for i, line in enumerate(rows):
        if front_matter:
            if i and line == "---":
                front_matter = False
            continue
        if fence:
            if line.strip().startswith(fence):
                fence = None
            continue
        start = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if start:
            fence = start[1]
            continue
        if line.startswith(("# ", "## ")) and line != "# Agentic Comms":
            raise ValueError(f"{document}:{i+1}: avoid heading underlines")
        if line.startswith("### "):
            if title and (i < 3 or rows[i-3:i] != ["", "---", ""]):
                raise ValueError(f"{document}:{i+1}: add a divider above this section")
            title = True
        if line == "---" and (rows[i+1:i+2] != [""] or
                              i + 2 >= len(rows) or not rows[i+2].startswith("### ")):
            raise ValueError(f"{document}:{i+1}: keep dividers at section boundaries")


def check_links(root):
    documents = list(root.rglob("*.md"))
    count = 0
    for document in documents:
        body = document.read_text(encoding="utf-8")
        check_sections(document.relative_to(root), body)
        if document.name == "README.md" and re.search(r"<(?:details|summary)\b", body, re.I):
            raise ValueError(f"Keep README sections visible in {document.relative_to(root)}")
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if link.startswith(("http://", "https://", "#")):
                continue
            target = (document.parent / unquote(link.split("#")[0])).resolve()
            if root not in target.parents or not target.is_file():
                raise ValueError(f"Broken link in {document.relative_to(root)}: {link}")
            count += 1
    print(f"{len(documents)} Markdown files, {count} local links")


def main():
    check_links(ROOT)
    with tempfile.TemporaryDirectory() as folder:
        index = install(Path(folder))
        check_links(index)
        index = index / "INDEX.md"
        before = index.read_bytes()
        try:
            install(Path(folder))
        except FileExistsError:
            if index.read_bytes() != before:
                raise RuntimeError("Existing notes were modified")
        else:
            raise RuntimeError("Reinstall overwrote the destination")

    policy = json.loads((ROOT / "sandbox/policy.json").read_text())
    cases = json.loads((ROOT / "sandbox/messages.json").read_text())
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("demo", ROOT / "sandbox/demo.py")
    demo = module_from_spec(spec)
    spec.loader.exec_module(demo)
    results = [result[0] for result in demo.simulate(cases, policy)]
    expected = ["reply", "decline", "escalate", "clarify", "soft decline", "firm decline",
                "transfer", "transfer", "suppress", "hold", "escalate", "ignore"]
    if results != expected:
        raise ValueError(results)
    changed = dict(policy, discount_limit=10)
    if demo.decide(cases[2], changed)[0] != "reply":
        raise ValueError("Discount rule did not change the outcome")
    run(["node", "--test", "relay/events.test.mjs"], cwd=ROOT, check=True)
    print("Memory copy, overwrite protection, starter decisions and relay examples passed.")


if __name__ == "__main__":
    main()
