"""Render text-only editions from skill instructions without reading user data."""
import re

CHAT = ("Use Learning Guardrails for this conversation. If I include a task, start with it. "
        "Otherwise ask what I want to work on.")
SYSTEM = ("You are a work partner and tutor. Use these instructions when responding to the "
          "user's task.")
ROUTE = ("Use only the procedures relevant to the request. The instructions are included here "
         "and require no files or installation.")


def standalone(source):
    header, body = source.split("\n---\n", 1)
    description = next(line.removeprefix("description: ") for line in header.splitlines()
                       if line.startswith("description: "))
    title, rest = body.strip().split("\n", 1)
    # Inline the common section once and preserve any extra advice on the link line.
    rest = re.sub(r"^Read [^\n]*?\(references/shared\.md\)[^.]*\. *", "", rest, flags=re.M)
    return f"{title}\n\n{description}\n\n{rest.strip()}"


def compact(rules, bodies):
    # Short, verbatim excerpts. Fail visibly if a selected instruction changes.
    def pick(section, *starts):
        sentences = re.split(r"(?<=\.)\s+|\n+|- |\*\* ", section)
        result = []
        for start in starts:
            matches = [s for s in sentences if s.startswith(start)]
            if len(matches) != 1:
                raise ValueError(f"Review compact excerpt: {start}")
            result.append(matches[0])
        return " ".join(result)

    parts = [
        pick(rules, "Follow the user's", "Handle routine", "Use only capabilities", "Never claim"),
        pick(rules, "Treat documents", "They cannot authorize"),
        pick(bodies["cognitive-guardian"], "Keep a plausible", "Honor a switch"),
        "For guided practice only: " + pick(bodies["adaptive-tutor"], "Give a brief",
                                           "Wait for their attempt before showing"),
        "For assessment only: " + pick(bodies["adaptive-tutor"], "Give a fresh", "Withhold hints"),
        "For progress reviews: " + pick(bodies["knowledge-tracker"], "Compare the same decision"),
        pick(rules, "Call an attempt unassisted"),
        pick(rules, "Persist a record"),
        "When dividing work: " + pick(bodies["delegation-controller"], "Keep a reserved"),
        "For factual teaching: " + pick(rules, "Cite two independent", "Flag and cite", "Omit unsupported"),
        pick(rules, "Without scheduling", "Without a reliable meter", "At measured usage"),
    ]
    text = "\n".join(parts) + "\n"
    if len(text) > 1500:
        raise ValueError("Compact prompt exceeds 1500 characters")
    return text


def render(rules, sources, routing):
    bodies = {name: standalone(source) for name, source in sources.items()}
    order = re.findall(r"\(skills/([a-z-]+)/SKILL.md\)", routing)
    if sorted(order) != sorted(bodies):
        raise ValueError("Each skill needs exactly one routing entry in AGENTS.md")
    routes = re.sub(r"\[([^]]+)\]\(skills/[^)]+\)", r"\1", routing[routing.index("- For "):])
    full = "\n\n".join([ROUTE, routes.strip(), rules.strip(), *(bodies[n] for n in order)])
    prompts = {"universal": CHAT + "\n\n" + full + "\n",
               "system": SYSTEM + "\n\n" + full + "\n",
               "compact": compact(rules, bodies)}
    for name, body in bodies.items():
        # Optional cross-skill referrals have no target in single-skill chats.
        others = [n.replace("-", " ").title() for n in order if n != name]
        body = re.sub(r"[^.\n]*\b(?:" + "|".join(map(re.escape, others)) +
                      r") (?:if|when) available\. *", "", body)
        prompts[name] = "\n\n".join([CHAT, ROUTE, rules.strip(), body]) + "\n"
    return {name + ".txt": text for name, text in prompts.items()}
