---
name: trace
description: Start, stop, or check status of trace collection for APO training data. Use to record sessions for prompt optimization.
---

<command-name>lightning:trace</command-name>

# Agent Lightning Trace Management

You are managing trace collection for APO (Automatic Prompt Optimization) training data.

## Commands

Parse `$ARGUMENTS` for the command: `start [name]`, `stop`, or `status`

### `start [name]` - Begin Session Capture

Start recording a new trace session:

```bash
# Create trace file with timestamp and optional name
TRACE_NAME="${1:-session}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
TRACE_ID="${TIMESTAMP}_${TRACE_NAME}"
TRACE_FILE=".omc/lightning/traces/active/${TRACE_ID}.jsonl"

# Initialize trace file with metadata
cat > "$TRACE_FILE" << EOF
{"type": "metadata", "trace_id": "$TRACE_ID", "started_at": "$(date -Iseconds)", "name": "$TRACE_NAME"}
EOF

# Save current trace pointer
cat > ".omc/lightning/traces/active/.current" << EOF
{"trace_id": "$TRACE_ID", "file": "$TRACE_FILE", "started_at": "$(date -Iseconds)"}
EOF

echo "Started trace: $TRACE_ID"
```

### `stop` - End and Save Trace

Stop the current trace and move to completed:

```bash
CURRENT_FILE=".omc/lightning/traces/active/.current"
if [ ! -f "$CURRENT_FILE" ]; then
  echo "No active trace to stop"
  exit 1
fi

TRACE_ID=$(jq -r '.trace_id' "$CURRENT_FILE")
TRACE_FILE=$(jq -r '.file' "$CURRENT_FILE")

# Add completion metadata
echo '{"type": "metadata", "completed_at": "'$(date -Iseconds)'"}' >> "$TRACE_FILE"

# Move to completed
mv "$TRACE_FILE" ".omc/lightning/traces/completed/"
rm "$CURRENT_FILE"

echo "Stopped and saved trace: $TRACE_ID"
```

### `status` - Check Active Trace

```bash
CURRENT_FILE=".omc/lightning/traces/active/.current"
if [ -f "$CURRENT_FILE" ]; then
  echo "Active trace:"
  cat "$CURRENT_FILE" | jq .
  TRACE_FILE=$(jq -r '.file' "$CURRENT_FILE")
  SPAN_COUNT=$(wc -l < "$TRACE_FILE")
  echo "Spans recorded: $SPAN_COUNT"
else
  echo "No active trace"
fi
```

## Span Format

Each trace is a JSONL file with span types:

| Type | Purpose |
|------|---------|
| `prompt` | User input |
| `response` | Assistant output |
| `tool_call` | Tool invocations |
| `reward` | Training signals |
| `annotation` | Labels for segments |

## Storage Locations

| Type | Path |
|------|------|
| Active traces | `.omc/lightning/traces/active/` |
| Completed traces | `.omc/lightning/traces/completed/` |
| Current pointer | `.omc/lightning/traces/active/.current` |

## Example Workflow

```bash
/lightning:trace start implement-auth  # Start
# ... work on task ...
/lightning:emit reward 0.9 "Clean implementation"
/lightning:trace stop  # Save
```

## Listing Traces

```bash
# List completed traces
ls -la .omc/lightning/traces/completed/*.jsonl 2>/dev/null

# Count and check APO readiness
COMPLETED=$(ls .omc/lightning/traces/completed/*.jsonl 2>/dev/null | wc -l)
echo "Completed: $COMPLETED, Ready for APO: $([ $COMPLETED -ge 10 ] && echo 'Yes' || echo 'No')"
```
