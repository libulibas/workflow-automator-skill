"""Example (needs ANTHROPIC_API_KEY)."""
from workflow import plan_workflow
import json
print(json.dumps(plan_workflow(
    "Read a list of leads, score each, keep hot leads"), indent=2))
