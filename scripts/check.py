"""Check docs, installation and sample policies using only local files."""
import hashlib
import json
import os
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


def markdown_files(root):
    for directory, subdirs, files in os.walk(root):
        subdirs[:] = [name for name in subdirs if name not in {".git", ".venv", "node_modules", "__pycache__"}]
        for name in files:
            if name.endswith(".md"):
                yield Path(directory, name)


def check_diagrams(root, documents):
    sources = {path.stem for path in (root / "diagrams").glob("*.mmd")}
    assets = {path.stem for path in (root / "assets/diagrams").glob("*.svg")}
    if not sources or sources != assets:
        raise ValueError(f"Unpaired diagram files: {sorted(sources ^ assets)}")

    for name in sorted(sources):
        source = (root / "diagrams" / (name + ".mmd")).read_bytes()
        asset = (root / "assets/diagrams" / (name + ".svg")).read_bytes()
        header, _, body = asset.partition(b"\n")
        stamp = re.fullmatch(r"<!-- Generated from diagrams/([a-z0-9_]+)\.mmd; source=([a-f0-9]{64}) "
                             r"renderer=[a-f0-9]{64} content=([a-f0-9]{64}) -->", header.decode("ascii"))
        if not stamp or stamp.groups() != (name, hashlib.sha256(source).hexdigest(),
                                           hashlib.sha256(body).hexdigest()):
            raise ValueError(f"{name}.svg is stale or edited. Regenerate it from its Mermaid source.")

    linked = set()
    for document in documents:
        body = document.read_text(encoding="utf-8")
        if re.search(r"^\s*(?:>\s*)*(?:[-*+]\s+)?(?:`{3,}|~{3,})\s*mermaid\b", body, re.I | re.M):
            raise ValueError(f"Publish a checked SVG for the inline Mermaid block in {document}")
        for image in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)", body):
            alt, url = image.groups()
            path = (document.parent / unquote(url)).resolve()
            if path.parent != root / "assets/diagrams":
                continue
            if not alt.strip():
                raise ValueError(f"Missing diagram description for {url} in {document}")
            # A reader should reach the matching source at the figure itself.
            caption = body[image.end():].split("</div>", 1)[0].split("![", 1)[0]
            nearby = re.findall(r"\]\(([^)]+\.mmd)\)", caption)
            source = root / "diagrams" / (path.stem + ".mmd")
            if source not in {(document.parent / unquote(link)).resolve() for link in nearby}:
                raise ValueError(f"Missing adjacent source link for {url} in {document}")
            linked.add(path.stem)
    if sources - linked:
        raise ValueError(f"Unreferenced diagram sources: {sorted(sources - linked)}")


def check_links(root):
    documents = list(markdown_files(root))
    check_diagrams(root, documents)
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
        for name in ("Response_Decision_Table.json", "Company_Communications_Template.md"):
            reference = Path("policies", name)
            if (index / reference).read_bytes() != (ROOT / reference).read_bytes():
                raise ValueError(f"Installed {name} differs from source")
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
                "transfer", "transfer", "suppress", "hold", "escalate", "ignore",
                "reply", "transfer", "reply", "hold", "reply", "clarify", "escalate", "hold",
                "hold", "suppress", "hold", "hold", "transfer", "create issue", "reserve work time"]
    if results != expected:
        raise ValueError(results)
    changed = dict(policy, discount_limit=10)
    if demo.decide(cases[2], changed)[0] != "reply":
        raise ValueError("Discount rule did not change the outcome")
    by_id = {case["message"]: case for case in cases}
    rules = demo.read_rules()
    if len({rule["id"] for rule in rules}) != len(rules):
        raise ValueError("Duplicate response rule ID")
    for rule in rules:
        values = {key: "fictional value" for key in demo.PLACEHOLDER.findall(rule["reply"] or "")}
        action, detail = demo.route(rule["audience"], rule["intent"], rule["when"], values, rules)
        if action != rule["action"] or not detail.startswith(rule["id"] + " / "):
            raise ValueError(f"Rule {rule['id']} cannot be exercised with its own facts")
    for message, rule_id in {
        "sample-4": "applicant.future", "sample-5": "applicant.no_fit",
        "sample-6": "applicant.open", "sample-11": "employee.policy",
        "sample-12": "employee.sensitive", "sample-13": "investor.deck",
        "sample-14": "investor.release_pending", "sample-15": "customer.status",
        "sample-16": "customer.verify", "sample-17": "customer.exception",
        "sample-18": "applicant.unknown",
        "review-missing-segment": "inbox.meeting_source_pending",
        "review-email-receipt": "inbox.meeting_already_answered",
        "intro-unverified": "investor.referral_unresolved",
        "intro-owner-pending": "investor.referral_owner_pending",
        "intro-owner-accepted": "investor.introduction_received",
        "review-missing-task": "inbox.meeting_issue",
        "review-missing-block": "inbox.meeting_work_block",
    }.items():
        _, detail = demo.decide(by_id[message], policy, rules)
        if not detail.startswith(rule_id + " / ") or demo.unresolved(detail):
            raise ValueError(f"{message} used the wrong rule or left a placeholder: {detail}")
    for field in ("future_roles", "no_foreseeable_roles"):
        conflict = dict(policy)
        conflict[field] = policy[field] + ["repair"]
        for skills_match in (False, True):
            applicant = dict(by_id["sample-6"], skills_match=skills_match)
            if demo.decide(applicant, conflict, rules)[0] != "hold":
                raise ValueError(f"Conflicting hiring records in {field} produced a decision")
    deck = by_id["sample-13"]
    for values in ({}, {"deck_link": "{{private_url}}"}, {"DECK_LINK": "[REDACTED:DECK_LINK]"}):
        if demo.decide(dict(deck, values=values), policy, rules)[0] != "hold":
            raise ValueError("Unresolved deck link escaped the sandbox hold")
    private_rules = [dict(rule, reply="{{hiring_plan}}") if rule["id"] == "investor.deck" else rule for rule in rules]
    if demo.decide(dict(deck, values={"hiring_plan": "internal only"}), policy, private_rules)[0] != "hold":
        raise ValueError("Internal policy field escaped the sandbox hold")
    if demo.decide(dict(deck, facts={"requested": "deck"}), policy, rules)[0] != "hold":
        raise ValueError("Missing release evidence produced a reply")
    if demo.decide(dict(deck, human=True), policy, rules)[0] != "hold":
        raise ValueError("Matched rule bypassed human takeover")
    if demo.decide(dict(deck, stop=True), policy, rules)[0] != "suppress":
        raise ValueError("Matched rule bypassed suppression")
    run(["node", "--test", "relay/events.test.mjs"], cwd=ROOT, check=True)
    print("Memory copy, overwrite protection, starter decisions and relay examples passed.")


if __name__ == "__main__":
    main()
