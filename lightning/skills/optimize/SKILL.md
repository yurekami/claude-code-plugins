---
name: optimize
description: Run APO (Automatic Prompt Optimization) training on collected traces. Requires 10+ completed traces with rewards.
---

<command-name>lightning:optimize</command-name>

# Agent Lightning APO Optimization

You are running Automatic Prompt Optimization (APO) using collected traces.

## Prerequisites

```bash
TRACE_COUNT=$(ls .omc/lightning/traces/completed/*.jsonl 2>/dev/null | wc -l)
echo "Traces: $TRACE_COUNT, Ready: $([ $TRACE_COUNT -ge 10 ] && echo 'Yes' || echo 'No (need 10+)')"
```

## Delegate to Trainer Agent

For APO training, delegate to the `lightning-trainer` agent:

```
Task(
  subagent_type="lightning-trainer",
  model="sonnet",
  prompt="Run APO training on traces in .omc/lightning/traces/completed/"
)
```

## APO Configuration

In `.omc/lightning/config.json`:

```json
{
  "apo": {
    "beam_width": 4,
    "depth": 3,
    "minibatch_size": 5,
    "model": "gpt-4o-mini"
  }
}
```

| Parameter | Default | Description |
|-----------|---------|-------------|
| `beam_width` | 4 | Candidate prompts to explore |
| `depth` | 3 | Optimization iterations |
| `minibatch_size` | 5 | Traces per step |
| `model` | gpt-4o-mini | Model for generating variants |

## Running APO

```python
from agentlightning import APO, TraceLoader
import json
from pathlib import Path

config = json.loads(Path(".omc/lightning/config.json").read_text())
apo_config = config.get("apo", {})

loader = TraceLoader(".omc/lightning/traces/completed")
traces = loader.load_all()

apo = APO(
    beam_width=apo_config.get("beam_width", 4),
    depth=apo_config.get("depth", 3),
    minibatch_size=apo_config.get("minibatch_size", 5),
    model=apo_config.get("model", "gpt-4o-mini")
)

results = apo.optimize(traces)
print(f"Improvement: {results.improvement:.1%}")
```

## APO Beam Search Process

```
Iteration 1: [Original] → [A: 0.72] [B: 0.68] [C: 0.75] [D: 0.70] → Select C
Iteration 2: [C] → [C1: 0.78] [C2: 0.74] [C3: 0.81] [C4: 0.76] → Select C3
Iteration 3: [C3] → [C3a: 0.79] [C3b: 0.83] [C3c: 0.80] [C3d: 0.82] → Select C3b

Final: C3b with 0.83 reward (+0.18 improvement)
```

## Resource Versioning

Optimized resources saved to `.omc/lightning/resources/`:

```
system_prompt.md          # Current version
system_prompt_v1.md       # Version 1
system_prompt_v2.md       # Version 2
versions.json             # Version metadata
```

## Example Output

```
=== APO Training Results ===

Configuration: beam_width=4, depth=3
Traces Used: 25

Progress:
  Iteration 1/3: 0.65 → 0.72 (+10.8%)
  Iteration 2/3: 0.72 → 0.78 (+8.3%)
  Iteration 3/3: 0.78 → 0.81 (+3.8%)

Results:
  Starting: 0.65, Final: 0.81
  Improvement: +24.6%

Saved: .omc/lightning/resources/system_prompt_v3.md

To apply: Copy to ~/.claude/CLAUDE.md
```

## Rollback

```bash
# List versions
cat .omc/lightning/resources/versions.json | jq '.system_prompt.versions | keys'

# Restore previous
cp .omc/lightning/resources/system_prompt_v2.md .omc/lightning/resources/system_prompt.md
```
