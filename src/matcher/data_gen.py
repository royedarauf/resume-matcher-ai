import json
import random
from datetime import datetime, timedelta
from pathlib import Path

START = datetime(2026, 1, 1)
CITIES = ["Karachi", "Lahore", "Islamabad", "Faisalabad", "Peshawar"]
TITLES = ["ML Engineer", "Data Analyst", "Backend Developer", "Frontend Developer"]
SKILLS = {
    "Python": ["Python", "python ", "PYTHON"],
    "Node.js": ["Node.js", "NodeJS", "node js"],
    "SQL": ["SQL", "sql", "Sql "],
    "React": ["React", "ReactJS", "react.js"],
    "Machine Learning": ["Machine Learning", "ML", "machine learning"],
    "FastAPI": ["FastAPI", "fast api"],
    "Docker": ["Docker", "docker "],
    "Git": ["Git", "git"],
}


def stamp(rng, first_day, last_day):
    seconds = rng.randrange(first_day * 86400, last_day * 86400)
    return (START + timedelta(seconds=seconds)).isoformat()


def write(path, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")


def generate(out_dir="data/synthetic", seed=42):
    rng = random.Random(seed)
    names = list(SKILLS)

    candidates, known = [], {}
    for i in range(1, 301):
        fresh = rng.random() < 0.2
        years = 0 if fresh else rng.randint(1, 10)
        skills = rng.sample(names, rng.randint(0, 2) if fresh else rng.randint(2, 6))
        raw = [rng.choice(SKILLS[s]) for s in skills]
        cid = f"C{i:04d}"
        known[cid] = skills
        candidates.append({
            "candidate_id": cid,
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": raw,
            "resume_text": f"{years} years experience. Skills: {', '.join(raw) or 'not listed'}.",
        })

    jobs = []
    for i in range(1, 61):
        picked = rng.sample(names, 5)
        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(TITLES),
            "required_skills": picked[:3],
            "preferred_skills": picked[3:],
            "created_at": stamp(rng, 0, 150),
        })

    pairs = [(c["candidate_id"], j) for c in candidates for j in jobs]
    outcomes = []
    for cid, job in rng.sample(pairs, 1200):
        match = len(set(known[cid]) & set(job["required_skills"]))
        created = datetime.fromisoformat(job["created_at"])
        first_day = (created - START).days + 1
        outcomes.append({
            "candidate_id": cid,
            "job_id": job["job_id"],
            "applied_at": stamp(rng, first_day, 181),
            "shortlisted": int(rng.random() < 0.05 + 0.25 * match),
        })

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    write(out / "candidates.jsonl", candidates)
    write(out / "jobs.jsonl", jobs)
    write(out / "outcomes.jsonl", outcomes)


if __name__ == "__main__":
    generate()
    print("Data generated: data/synthetic")
