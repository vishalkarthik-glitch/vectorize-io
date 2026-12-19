"""Plant Incident Memory Agent: core idea in ~60 lines.
Usage:
  python agent.py seed                      # load past incidents into Hindsight memory
  python agent.py ask "ALARM TEXT"          # advice WITH memory
  python agent.py ask "ALARM TEXT" --nomem  # advice WITHOUT memory (for the before/after demo)
  python agent.py log "what happened + fix" # store a new incident (the agent learns)
"""
import os, sys
from dotenv import load_dotenv
from hindsight_client import Hindsight
from openai import OpenAI
from incidents import INCIDENTS

load_dotenv()
BANK = "plant-incidents"
MODEL = "openai/gpt-oss-120b"

hs = Hindsight(
    base_url=os.environ.get("HINDSIGHT_BASE_URL", "http://localhost:8888"),
    api_key=os.environ.get("HINDSIGHT_API_KEY") or None,
)
llm = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])


def recall_history(alarm: str) -> str:
    result = hs.recall(bank_id=BANK, query=alarm)           # HINDSIGHT: recall
    items = getattr(result, "results", result)
    return "\n".join(f"- {getattr(i, 'text', i)}" for i in items) or "(no history)"


def advise(alarm: str, use_memory: bool = True) -> str:
    history = recall_history(alarm) if use_memory else "(memory disabled)"
    if use_memory:
        print("\n--- Recalled from Hindsight ---\n" + history + "\n")
    prompt = (
        "You are a process safety assistant for a chemical plant control room.\n"
        f"NEW ALARM: {alarm}\n\nRELEVANT PAST INCIDENTS FROM PLANT MEMORY:\n{history}\n\n"
        "Give: 1) most likely cause (cite past incident dates if relevant), "
        "2) immediate operator actions, 3) what to check next. Be concise and safety-first."
    )
    r = llm.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return r.choices[0].message.content


def seed():
    for text in INCIDENTS:
        hs.retain(bank_id=BANK, content=text, context="plant incident log")  # HINDSIGHT: retain
    print(f"Retained {len(INCIDENTS)} incidents.")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "seed":
        seed()
    elif cmd == "ask":
        print(advise(sys.argv[2], use_memory="--nomem" not in sys.argv))
    elif cmd == "log":
        hs.retain(bank_id=BANK, content=sys.argv[2], context="plant incident log")
        print("Incident stored. The agent will recall it next time.")
    else:
        print(__doc__)
