#!/usr/bin/env python3
"""Simple job application tracker. Data in jobs.json next to this file."""
import json, sys
from pathlib import Path
from datetime import date

FILE = Path(__file__).with_name("jobs.json")

def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []

def save(jobs):
    FILE.write_text(json.dumps(jobs, indent=2))

def add(company, role, status="applied", deadline="", link=""):
    jobs = load()
    jobs.append({"company": company, "role": role, "status": status,
                 "applied": str(date.today()), "deadline": deadline, "link": link})
    save(jobs); print(f"Added: {company} - {role}")

def list_jobs(status=None):
    jobs = [j for j in load() if not status or j["status"] == status]
    if not jobs: print("No jobs."); return
    for i, j in enumerate(jobs, 1):
        print(f"{i}. {j['company']} | {j['role']} | {j['status']} | applied {j['applied']} | deadline {j['deadline'] or '-'}")

def update(index, status):
    jobs = load(); jobs[index-1]["status"] = status; save(jobs)
    print(f"Updated {jobs[index-1]['company']} -> {status}")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "add": add(sys.argv[2], sys.argv[3], *(sys.argv[4:7]))
    elif cmd == "list": list_jobs(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "update": update(int(sys.argv[2]), sys.argv[3])
    else: print("Usage: add <company> <role> [status] [deadline] [link] | list [status] | update <n> <status>")
