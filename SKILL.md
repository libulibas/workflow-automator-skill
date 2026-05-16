---
name: workflow-automator-skill
description: Converts plain-English workflow descriptions into multi-step agent pipelines.
---

# workflow-automator-skill

Converts plain-English workflow descriptions into multi-step agent pipelines.

## When Claude should use this
When the user describes a process they want decomposed/automated.

## Usage

```python
from workflow import plan_workflow
print(plan_workflow('read csv, score leads, save hot ones'))
```

Run the example: `python example.py`
