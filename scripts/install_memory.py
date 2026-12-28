"""Install the linked reference material without modifying existing notes."""
import argparse
import re
import shutil
from pathlib import Path
from urllib.parse import unquote

from file_index import CATALOG, build

ROOT = Path(__file__).resolve().parents[1]
GUIDES = (
    "architecture", "channels", "costs", "integrations", "memory", "policies",
    "relay", "roles", "sandbox", "setup", "skills", "troubleshooting",
)


def install(parent):
    destination = parent.expanduser().resolve() / "Agentic_Communication_System"
    if ROOT in destination.parents:
        raise ValueError("Choose a private destination outside the template.")
    destination.mkdir(parents=True, exist_ok=False, mode=0o700)
    paths = [ROOT / name for name in ("README.md", "SETUP-PROMPT.md", "AGENTS.md", "CONTRIBUTING.md", "LICENSE", "llms.txt")]
    paths.extend((ROOT / "assets").glob("*.svg"))
    paths.extend((ROOT / "diagrams").glob("*.mmd"))
    paths.append(ROOT / "assets/star_view_galaxy.webp")
    paths.append(ROOT / "policies/Response_Decision_Table.json")
    for folder in GUIDES:
        paths.extend((ROOT / folder).rglob("*.md"))
    for example in ("sandbox/policy.json", "sandbox/messages.json", "relay/events.mjs",
                    "relay/worker.mjs", "relay/wrangler.jsonc", "relay/events.test.mjs",
                    "relay/runtime.test.cjs"):
        paths.append(ROOT / example)
    bridge = ROOT / "integrations/grokbot"
    for filename in ("bridge.py", "server.py", "requirements.txt"):
        paths.append(bridge / filename)
    paths.extend(bridge.glob("test*.py"))
    # Do not add local notes or dependencies to an agent's published reference set.
    catalog = (ROOT / CATALOG).read_text(encoding="utf-8")
    published = {ROOT / unquote(link) for link in re.findall(r"^- \[[^\n]+?\]\(([^)]+)\)", catalog, re.M)}
    paths = [path for path in paths if path in published]
    for path in paths:
        if path.is_symlink() or path.resolve() != path:
            raise ValueError("Guide must be an ordinary file inside the template.")
        target = destination / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    (destination / "INDEX.md").write_text(
        "### Communication system\n\n[Memory map](memory/README.md) · "
        "[Agent instructions](AGENTS.md) · [Setup](SETUP-PROMPT.md) · "
        "[Policy skill](skills/communication-policy/SKILL.md) · [Overview](README.md) · "
        "[Bundle file index](FILE_INDEX.md)\n\n"
        "This copy contains instructions and fictional examples. "
        "Run executable examples from the source checkout. Keep private facts separate.\n",
        encoding="utf-8",
    )
    bundle_files = [path.relative_to(ROOT) for path in paths] + [Path("INDEX.md")]
    (destination / CATALOG).write_text(build(destination, bundle_files), encoding="utf-8")
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent", type=Path)
    args = parser.parse_args()
    try:
        print(install(args.parent) / "INDEX.md")
    except FileExistsError:
        parser.error("Destination exists. Choose a new parent and compare copies privately.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
