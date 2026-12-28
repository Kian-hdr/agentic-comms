"""Simulate decisions using fictional facts. No network or provider tools."""
import json
import re
from functools import lru_cache
from pathlib import Path


FOLDER = Path(__file__).resolve().parent
TABLE_PATH = FOLDER.parent / "policies/Response_Decision_Table.json"
PLACEHOLDER = re.compile(r"\{\{([a-z][a-z_0-9]*)\}\}")


@lru_cache(maxsize=1)
def read_table():
    return json.loads(TABLE_PATH.read_text(encoding="utf-8"))


def read_rules():
    return read_table()["rules"]


def unresolved(value):
    # Older private copies may still supply a bracketed marker as a field value.
    return any(marker in value for marker in ("{{", "}}", "[PLACEHOLDER", "[REDACTED"))


def route(audience, intent, facts, values, rules):
    """Use only the fixture's verified facts and values, never inbound text."""
    if not isinstance(facts, dict) or not isinstance(values, dict):
        return "hold", "Check the verified facts and values for this case."
    matches = [
        rule for rule in rules
        if rule["audience"] == audience and rule["intent"] == intent
        and all(key in facts and facts[key] == expected
                for key, expected in rule["when"].items())
    ]
    if len(matches) != 1:
        return "hold", "No unique rule matches the verified facts."

    rule = matches[0]
    detail = f"{rule['id']} / {rule['owner']}"
    if rule["reply"] is None:
        return rule["action"], f"{detail} / No outward reply. Internal instruction: {rule['instruction']}"

    template = rule["reply"]
    bindings = {}
    for match in PLACEHOLDER.finditer(template):
        key = match.group(1)
        if match.group() not in read_table()["placeholders"]:
            return "hold", f"{detail} / This field is outside the approved reply fields."
        value = values.get(key, values.get(key.upper()))
        if not isinstance(value, str) or not value.strip() or unresolved(value):
            return "hold", f"{detail} / Missing verified value for {key}."
        bindings[key] = value
    wording = PLACEHOLDER.sub(lambda match: bindings[match.group(1)], template)
    if unresolved(wording):
        return "hold", f"{detail} / Unresolved placeholder."
    return rule["action"], f"{detail} / {wording}"


def decide(case, policy, rules=None):
    if case.get("stop"):
        return "suppress", "opt-out"
    if case.get("human"):
        return "hold", "human takeover"
    topic = case["topic"]
    if topic == "routing":
        return route(case.get("audience"), case.get("intent"), case.get("facts", {}),
                     case.get("values", {}), read_rules() if rules is None else rules)
    if topic in policy["specialists"]:
        return "transfer", policy["specialists"][topic]
    if topic == "hiring":
        job = case.get("job")
        if not job:
            return "clarify", "Which role are you looking for?"
        role_lists = {
            "open_match": policy["open_roles"],
            "future_match": policy["future_roles"],
            "no_foreseeable_match": policy.get("no_foreseeable_roles", []),
        }
        matches = [classification for classification, roles in role_lists.items() if job in roles]
        fit = "unknown"
        if len(matches) == 1 and (matches[0] == "no_foreseeable_match" or case.get("skills_match") is True):
            fit = matches[0]
        return route("applicant", "application", {"hiring_fit": fit},
                     case.get("values", {}), read_rules() if rules is None else rules)
    if topic == "discount":
        discount = case.get("percent")
        if discount is None:
            return "clarify", "What discount did you have in mind?"
        if not case.get("eligible"):
            return "decline", "This order falls outside the discount program."
        if 0 <= discount <= policy["discount_limit"]:
            return "reply", f"This order qualifies for {discount}% off."
        return "escalate", "Discount exceeds delegated authority."
    fact = policy["catalog"].get(topic)
    if fact and fact["audience"] != "public":
        return "decline", "I can share our published prices."
    if fact and fact["current"]:
        return "reply", fact["answer"]
    return "escalate", "No current source after lookup and clarification."


def simulate(cases, policy, rules=None):
    if rules is None:
        rules = read_rules()
    seen = set()
    for case in cases:
        key = case["channel"], case["account"], case["message"]
        if key in seen:
            yield "ignore", "duplicate"
            continue
        seen.add(key)
        yield decide(case, policy, rules)


if __name__ == "__main__":
    policy = json.loads((FOLDER / "policy.json").read_text(encoding="utf-8"))
    cases = json.loads((FOLDER / "messages.json").read_text(encoding="utf-8"))
    for case, (action, detail) in zip(cases, simulate(cases, policy)):
        print(f"{case['question']}\n  {action}: {detail}")
