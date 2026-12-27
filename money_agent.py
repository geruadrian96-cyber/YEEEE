#!/usr/bin/env python3
"""
Money Agent v1 - Gig finder checklist + Freelance draft helper.
No API key needed. It does NOT apply, message clients, or spend money.
You approve every external step.
"""
import json
from pathlib import Path

GIG_SOURCES = [
    ("Mercor", "Romanian language / business tasks", "https://www.mercor.com"),
    ("micro1", "Romanian + English remote tasks", "https://www.micro1.ai"),
    ("AfterQuery", "Expert / business tasks", "https://www.afterquery.com"),
    ("Outlier", "Language / reasoning tasks", "https://outlier.ai"),
]
FREELANCE_SERVICES = [
    ("CV writing", "HR/admin/warehouse CVs, STAR answers", "£20-£50 per CV"),
    ("Cover letters", "Tailored to job advert", "£10-£25 each"),
    ("Business plan help", "Structure, market, costs (no fake forecasts)", "£50-£150"),
    ("Excel tracker", "Budget, rota, job tracker spreadsheets", "£25-£75"),
    ("Romanian-English", "Translation / proofreading short docs", "£15-£30/hr"),
]

def gigs():
    print("GIG SOURCES - check manually, apply yourself:")
    for name, what, url in GIG_SOURCES:
        print(f"- {name}: {what}\n  {url}")
    print("\nRules: no fees to join, no face-photo tasks for pennies,")
    print("no AI help on assessments that ban it, check payout method first.")

def freelance():
    print("FREELANCE SERVICES you can sell (agent drafts, you deliver):")
    for name, what, price in FREELANCE_SERVICES:
        print(f"- {name}: {what} | guide {price}")
    print("\nPlatforms: Fiverr, Upwork, PeoplePerHour. Start 1 service, 1 gig page.")

def pitch(service, client_need):
    print(f"""Hi, I can help with {service}.
You need: {client_need}
I have BA Business and Management studies completed (award pending),
5 years manufacturing, 3 years Unite workplace rep, HR/admin focus.
I will deliver a clean first draft, then 1 revision.
Message me your deadline and I confirm price before starting.""")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gigs"
    if cmd == "gigs": gigs()
    elif cmd == "freelance": freelance()
    elif cmd == "pitch": pitch(sys.argv[2], " ".join(sys.argv[3:]))
    else: print("Usage: gigs | freelance | pitch <service> <client need>")
