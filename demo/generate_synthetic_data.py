"""Generate fully invented interview records for the public dashboard demo.

No real interview, laboratory or institution was used as input. All probabilities
below were made up by hand, so the results say nothing about any real survey.

Usage: python generate_synthetic_data.py > synthetic_interviews.json
"""
import datetime as dt
import json
import random

SEED = 7
N = 120
rng = random.Random(SEED)

DOMAINS = {"Engineering": 30, "Life sciences": 28, "Physical sciences": 26,
           "Computing": 20, "Social sciences": 16, "Humanities": 6}  # listed groups
DOMAIN_WEIGHTS = [28, 26, 24, 18, 14, 3]
ROLES = {"professor": 25, "scientist_postdoc": 35, "doctoral": 45, "technical_staff": 15}

SINGLE = {
    "ai_role": {"secretary": 15, "librarian": 30, "microscope": 20, "muse": 25, "lab_partner": 10},
    "ai_delegation": {"L0": 10, "L1": 35, "L2": 30, "L3": 15, "L4": 6, "unknown": 4},
    "ai_attitude": {"positive": 45, "mixed": 40, "negative": 15},
}
MULTI = {  # value: probability of being mentioned
    "ai_tools": {"general_chatbot": .75, "coding_assistant": .45, "literature_search_tool": .35,
                 "institution_hosted_model": .25, "local_open_model": .15, "image_analysis_tool": .2},
    "research_stage": {"literature_review": .55, "coding": .5, "data_analysis": .5, "writing": .4,
                       "ideation": .25, "experimental_design": .2, "validation": .15},
    "reported_benefit": {"time_saving": .55, "learning_support": .4, "writing_quality": .35,
                         "task_automation": .3, "error_detection": .2},
    "main_barrier": {"confidentiality": .45, "reliability": .4, "skills_gap": .35, "cost": .25,
                     "reproducibility": .3, "integration_effort": .2},
    "desired_ai_capability": {"research_data_management": .35, "secure_hosted_ai": .35, "training": .3,
                              "analysis_automation": .25, "reliable_citations": .2},
}
DEFINITIONS = {
    "L0": "No AI is used.", "L1": "Researcher directs; AI executes precise requests.",
    "L2": "Researcher and AI work on the task together.", "L3": "AI leads and consults the researcher.",
    "L4": "AI works alone; researcher approves key steps.", "unknown": "Could not be classified.",
}


def pick(weights):
    return rng.choices(list(weights), list(weights.values()))[0]


def pick_many(probabilities):
    return [v for v, p in probabilities.items() if rng.random() < p] or ["not_reported"]


def record(i):
    domain = rng.choices(list(DOMAINS), DOMAIN_WEIGHTS)[0]
    role = pick(ROLES)
    day = dt.date(2030, 1, 7) + dt.timedelta(weeks=rng.randrange(12), days=rng.randrange(5))
    row = {"id": f"DEMO-{i:03d}", "date": day.isoformat(),
           "lab": f"{domain} group {rng.randint(1, DOMAINS[domain]):02d}",
           "faculty": domain, "roles": [role], "role_groups": [role]}
    row.update({f: pick(w) for f, w in SINGLE.items()})
    row.update({f: pick_many(p) for f, p in MULTI.items()})
    return row


def validate(rows):
    """Fail loudly if a record breaks the codebook."""
    assert len({r["id"] for r in rows}) == len(rows), "duplicate id"
    for r in rows:
        assert r["faculty"] in DOMAINS and r["roles"][0] in ROLES, r["id"]
        for f, w in SINGLE.items():
            assert r[f] in w, (r["id"], f)
        for f, p in MULTI.items():
            assert set(r[f]) <= set(p) or r[f] == ["not_reported"], (r["id"], f)


def main():
    rows = sorted((record(i + 1) for i in range(N)), key=lambda r: r["date"])
    validate(rows)
    fields = {f: {"policy": "closed", "order": list(w), "definitions": DEFINITIONS if f == "ai_delegation" else {}}
              for f, w in SINGLE.items()}
    fields.update({f: {"policy": "open", "order": list(p), "definitions": {}} for f, p in MULTI.items()})
    print(json.dumps({"seed": SEED, "interviews": rows, "labs": {}, "labs_per_faculty": DOMAINS, "fields": fields,
                      "faculties": list(DOMAINS), "role_groups": list(ROLES)}))


if __name__ == "__main__":
    main()
