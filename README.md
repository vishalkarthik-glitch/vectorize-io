# Plant Incident Memory Agent

An AI assistant for chemical plant control rooms that remembers every past incident
(root cause, fix, downtime) using [Hindsight](https://github.com/vectorize-io/hindsight) agent memory.

**Core idea:** when an alarm fires, the agent recalls similar past incidents and tells the operator
what actually caused it last time and what fixed it, instead of giving generic advice.

## Run
```bash
pip install -r requirements.txt
cp .env.example .env   # add your keys
python agent.py seed
python agent.py ask "Reactor R-201 high pressure alarm PAH-201 at 18 bar" --nomem   # before
python agent.py ask "Reactor R-201 high pressure alarm PAH-201 at 18 bar"           # after
python agent.py log "2026-01-10 R-201 PAH-201 again. Cause: TV-201 stuck. Fix: bypass cooling."
```

## Where Hindsight is used
- `retain`: every incident is stored (`seed`, `log`)
- `recall`: every new alarm retrieves similar past incidents before the LLM answers

## Future scope
Multi-unit plants, live DCS/SCADA alarm feed, shift handover summaries, audit reports with `reflect`.



## Tools used

- **Hindsight** (agent memory by Vectorize): retain and recall for incident history. https://github.com/vectorize-io/hindsight
- **Band AI desktop**: used during development and testing of this project. https://www.band.ai
- **Groq** LLM through the OpenAI-compatible API.

Built with Code.in.
