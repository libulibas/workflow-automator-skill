import os, sys
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
MODEL = "claude-sonnet-4-20250514"

def claude(prompt, system="", max_tokens=2000):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY (copy .env.example to .env).")
    c = Anthropic(api_key=key)
    kw = dict(model=MODEL, max_tokens=max_tokens,
              messages=[{"role": "user", "content": prompt}])
    if system:
        kw["system"] = system
    r = c.messages.create(**kw)
    return "".join(b.text for b in r.content if b.type == "text")


"""workflow-automator-skill implementation."""
import json, re

def plan_workflow(description: str) -> dict:
    schema = ('{"goal":"...","steps":[{"id":1,"action":"...",'
              '"inputs":["..."],"produces":"...","tool":"llm"}]}')
    raw = claude(f"Decompose into ordered steps. Return ONLY JSON {schema}\n\n"
                 f"Workflow: {description}",
                 system="You output valid JSON workflow plans only.")
    m = re.search(r"\{.*\}", raw, re.DOTALL)
    return json.loads(m.group(0) if m else raw)

def run_workflow(plan, tools=None, ctx=None):
    tools, ctx = tools or {}, dict(ctx or {})
    for s in plan["steps"]:
        out = tools[s["tool"]](ctx, s) if s.get("tool") in tools else \
            claude(f"Goal {plan['goal']}; ctx {ctx}; do: {s['action']}")
        ctx[s["produces"]] = out
    return ctx
