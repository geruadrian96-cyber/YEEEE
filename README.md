# YEEEE

Adrian's projects. First build: job application tracker.

## Job Tracker
```bash
python job_tracker.py add "GXO" "Warehouse First Line Manager" applied 2027-01-10
python job_tracker.py list
python job_tracker.py list applied
python job_tracker.py update 1 interview
```
Statuses: saved, applied, interview, offer, rejected.
Data stored locally in `jobs.json` (not committed with personal data).

## Money Agent
```bash
python money_agent.py gigs
python money_agent.py freelance
python money_agent.py pitch "CV writing" "warehouse team leader CV"
```
Gig finder checklist + freelance pitch helper. No auto-apply, no spending.
