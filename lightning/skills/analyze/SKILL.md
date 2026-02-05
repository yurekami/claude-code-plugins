---
name: analyze
description: Analyze collected traces for patterns, failure modes, and improvement opportunities. Generates reports on agent performance.
---

<command-name>lightning:analyze</command-name>

# Agent Lightning Trace Analysis

You are analyzing collected traces to understand agent performance patterns.

## Prerequisites

```bash
ls .omc/lightning/traces/completed/*.jsonl 2>/dev/null | wc -l
```

## Delegate to Analyst Agent

For comprehensive analysis, delegate to the `lightning-analyst` agent:

```
Task(
  subagent_type="lightning-analyst",
  model="sonnet",
  prompt="Analyze all traces in .omc/lightning/traces/completed/ and generate a report"
)
```

## Quick Analysis Commands

### Aggregate Rewards

```bash
cat .omc/lightning/traces/completed/*.jsonl 2>/dev/null | \
  grep '"type": "reward"' | \
  jq -s '[.[].value] | {count: length, mean: (add / length), min: min, max: max}'
```

### Count Annotations by Label

```bash
cat .omc/lightning/traces/completed/*.jsonl 2>/dev/null | \
  grep '"type": "annotation"' | \
  jq -r '.label' | sort | uniq -c | sort -rn
```

### Analyze Tool Usage

```bash
cat .omc/lightning/traces/completed/*.jsonl 2>/dev/null | \
  grep '"type": "tool_call"' | \
  jq -r '.tool' | sort | uniq -c | sort -rn
```

## Python Analysis

```python
import json
from pathlib import Path
from collections import Counter
import statistics

traces = []
for f in Path(".omc/lightning/traces/completed").glob("*.jsonl"):
    with open(f) as fp:
        spans = [json.loads(line) for line in fp]
        traces.append({"file": f.name, "spans": spans})

# Analyze rewards
rewards = [s["value"] for t in traces for s in t["spans"] if s.get("type") == "reward"]
if rewards:
    print(f"Rewards: {len(rewards)}, Mean: {statistics.mean(rewards):.2f}")

# Analyze annotations
labels = Counter(s["label"] for t in traces for s in t["spans"] if s.get("type") == "annotation")
print(f"Top annotations: {labels.most_common(5)}")
```

## Report Structure

Reports saved to `.omc/lightning/reports/`:

```json
{
  "generated_at": "2024-01-15T15:00:00Z",
  "trace_count": 25,
  "summary": {
    "total_spans": 1250,
    "avg_reward": 0.72
  },
  "reward_distribution": {
    "excellent": 12, "good": 18, "neutral": 8, "poor": 5, "bad": 2
  },
  "patterns": {
    "successful_patterns": [...],
    "failure_patterns": [...],
    "improvement_opportunities": [...]
  }
}
```

## Example Output

```
=== Agent Lightning Trace Analysis ===

Traces: 25 completed
APO Ready: Yes (10+ traces)

Reward Summary:
  Mean: 0.72
  Distribution: 12 excellent, 18 good, 8 neutral

Top Annotations:
  good_practice: 15
  user_correction: 8

Recommendations:
  1. Review user_correction patterns
  2. Ready for APO training
```

## Next Steps

After analysis, run `/lightning:optimize` to start APO training.
