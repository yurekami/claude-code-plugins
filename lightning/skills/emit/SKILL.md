---
name: emit
description: Emit rewards or annotations to an active trace. Use to add training signals for APO optimization.
---

<command-name>lightning:emit</command-name>

# Agent Lightning Emit

You are emitting training signals (rewards and annotations) to an active trace.

## Prerequisites

An active trace must be running:
```bash
cat .omc/lightning/traces/active/.current 2>/dev/null || echo "No active trace"
```

## Commands

Parse `$ARGUMENTS` for: `reward <value> <reason>` or `annotate <label> <description>`

### `reward <value> <reason>` - Emit Training Signal

Add a reward signal (-1.0 to 1.0):

```bash
VALUE=$1
REASON=$2
TRACE_FILE=$(jq -r '.file' .omc/lightning/traces/active/.current)

cat >> "$TRACE_FILE" << EOF
{"type": "reward", "timestamp": "$(date -Iseconds)", "value": $VALUE, "reason": "$REASON"}
EOF

echo "Emitted reward: $VALUE ($REASON)"
```

**Reward Value Guide:**

| Value | Meaning | Example |
|-------|---------|---------|
| 1.0 | Perfect | Tests pass, clean code |
| 0.8 | Good | Working, minor issues |
| 0.5 | Acceptable | Works but needs improvement |
| 0.0 | Neutral | Neither good nor bad |
| -0.5 | Poor | Has issues, needs rework |
| -1.0 | Bad | Completely wrong |

### `annotate <label> <description>` - Add Label

```bash
LABEL=$1
DESCRIPTION=$2
TRACE_FILE=$(jq -r '.file' .omc/lightning/traces/active/.current)

cat >> "$TRACE_FILE" << EOF
{"type": "annotation", "timestamp": "$(date -Iseconds)", "label": "$LABEL", "description": "$DESCRIPTION"}
EOF

echo "Added annotation: $LABEL"
```

**Common Labels:**

| Label | Use For |
|-------|---------|
| `good_practice` | Exemplary code |
| `bad_practice` | Anti-pattern |
| `user_correction` | User had to correct agent |
| `iteration` | Required multiple attempts |
| `first_try` | Got it right first time |

## Auto-Reward Configuration

In `.omc/lightning/config.json`:

```json
{
  "tracing": {
    "auto_reward": {
      "test_pass": 1.0,
      "test_fail": -0.5,
      "build_success": 0.5,
      "build_fail": -0.3
    }
  }
}
```

## Examples

```bash
# After successful test run
/lightning:emit reward 1.0 "All tests pass on first try"

# After user correction
/lightning:emit annotate user_correction "User corrected import"
/lightning:emit reward -0.3 "Required user intervention"

# After clever solution
/lightning:emit annotate clever_solution "Used memoization"
/lightning:emit reward 0.9 "Elegant performance fix"
```

## Best Practices

1. Emit rewards at key decision points, not every action
2. Use consistent labeling
3. Be objective - accurate signals improve training
4. Note user corrections - high-value training signals
5. Mark first-try successes
