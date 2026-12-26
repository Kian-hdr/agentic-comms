"""Simulate decisions using fictional facts. No network or provider tools."""
import json
from pathlib import Path


def decide(case, policy):
    if case.get("stop"):
        return "suppress", "opt-out"
    if case.get("human"):
        return "hold", "human takeover"
    topic = case["topic"]
    if topic in policy["specialists"]:
        return "transfer", policy["specialists"][topic]
    if topic == "hiring":
        job = case.get("job")
        if not job:
            return "clarify", "Which role are you looking for?"
        if job in policy["open_roles"]:
            return "transfer", "recruiting"
        if job in policy["future_roles"]:
            return "soft decline", "We have no opening now. Please check again next season."
        return "firm decline", "We do not hire for this role. Thanks for asking."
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


def simulate(cases, policy):
    seen = set()
    for case in cases:
        key = case["channel"], case["account"], case["message"]
        if key in seen:
            yield "ignore", "duplicate"
            continue
        seen.add(key)
        yield decide(case, policy)


if __name__ == "__main__":
    folder = Path(__file__).parent
    policy = json.loads((folder / "policy.json").read_text(encoding="utf-8"))
    cases = json.loads((folder / "messages.json").read_text(encoding="utf-8"))
    for case, (action, detail) in zip(cases, simulate(cases, policy)):
        print(f"{case['question']}\n  {action}: {detail}")
