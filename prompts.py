import json, re
from pathlib import Path
from pydantic import BaseModel, ValidationError
from data import RESUMES, TICKETS
from llm import MODEL, ask

out = [f"# Task 4 results (model: {MODEL})"]


def log(line=""):
    out.append(line)
    print(line.encode("ascii", "replace").decode())
    Path("results/task4.md").write_text("\n".join(out), encoding="utf-8")


def first(words, text):
    m = re.search("|".join(words), text, re.I)
    return m.group(0).capitalize() if m else None


log("\n## 1. Classification accuracy (temperature 0)")
for v in ("v1", "v2", "v3"):
    template = Path(f"prompts/{v}.txt").read_text(encoding="utf-8")
    cat_ok = both_ok = 0
    for ticket, cat, pri in TICKETS:
        reply = ask(template.replace("{ticket}", ticket))
        c = first(["Billing", "Technical", "Account"], reply)
        p = first(["High", "Medium", "Low"], reply)
        cat_ok += c == cat
        both_ok += c == cat and p == pri
    log(f"{v}: category {cat_ok}/15 | category+priority {both_ok}/15 ({both_ok / 15:.0%})  ")

log("\n## 2. Chain-of-thought")
PROBLEMS = [
    ("A train runs at 60 km/h for 2.5 hours. Distance in km?", 150),
    ("A shirt costs 800. 25% discount, then 10% tax. Final price?", 660),
    ("5 machines make 5 items in 5 minutes. Minutes for 100 machines to make 100 items?", 5),
    ("A bat and ball cost 110. The bat costs 100 more than the ball. Ball price?", 5),
    ("A tank 3/4 full has 90 L. After using 40 L, how many litres are needed to fill it?", 70),
]
for label, suffix in (("Without CoT", "Do not explain."), ("With CoT", "Think step by step.")):
    score = 0
    for question, answer in PROBLEMS:
        reply = ask(f"{question}\n{suffix} End with 'ANSWER: <number>'.")
        found = re.findall(r"ANSWER:[^\d\n]*(\d+(?:\.\d+)?)", reply.replace(",", ""), re.I)
        score += bool(found) and float(found[-1]) == answer
    log(f"{label}: {score}/5  ")

log("\n## 3. Temperature and top-p")
CREATIVE = "Write a one-line slogan for a tea shop."
settings = [(f"temperature={t}", t, None) for t in (0, 0.7, 1.2)]
settings += [(f"top_p={p} (temperature=1)", 1.0, p) for p in (0.3, 0.95)]
for label, t, p in settings:
    replies = [ask(CREATIVE, temperature=t, top_p=p, run=i) for i in range(5)]
    log(f"\n**{label}**: {len(set(replies))}/5 unique")
    for r in replies:
        log(f"- {' '.join(r.split())}")


class Resume(BaseModel):
    name: str
    skills: list[str]
    years_experience: float


log("\n## 4. Structured output")
for label, mode in (("Plain", False), ("JSON mode", True)):
    invalid = wrong = 0
    for text, name, skills, years in RESUMES:
        reply = ask(f"Extract name, skills (list) and years_experience (number) as JSON "
                    f"with keys name, skills, years_experience.\n{text}", json_mode=mode)
        try:
            r = Resume.model_validate(json.loads(reply))
            wrong += not (r.name.lower() == name.lower() and r.years_experience == years
                          and {s.lower() for s in r.skills} == {s.lower() for s in skills})
        except (json.JSONDecodeError, ValidationError):
            invalid += 1
    log(f"{label}: {invalid}/5 invalid JSON, {wrong} valid but different from expected  ")

log("\n## 5. Bad prompts rewritten")
PAIRS = [
    ("Tell me about Python.",
     "Explain 3 reasons Python is used in data analysis, one line each, for a beginner."),
    ("Fix my email: send report fast",
     "Rewrite 'send report fast' as a polite 2-sentence email to my manager."),
    ("Make it better: our app is good",
     "Improve this app store line 'our app is good'. It is an expense tracker for "
     "students. Max 15 words, give one option."),
]
for bad, good in PAIRS:
    for label, prompt in (("Bad", bad), ("Improved", good)):
        log(f"\n**{label} prompt:** {prompt}\n\n{ask(prompt)}")
log("\nWhat improved: clear task, audience, context, length and output format.")
