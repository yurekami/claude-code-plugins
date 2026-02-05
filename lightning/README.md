# Lightning Plugin

Agent Lightning integration for APO (Automatic Prompt Optimization). Collect session traces, emit rewards, analyze patterns, and run APO training to improve prompts.

## Features

- **Session Tracing**: Record agent sessions for training data
- **Reward Emission**: Add training signals for prompt optimization
- **Trace Analysis**: Identify patterns and improvement opportunities
- **APO Training**: Run beam search to optimize prompts

## Prerequisites

- Claude Code v1.0.33+
- Python 3.10+
- Agent Lightning package: `pip install agentlightning[apo]`

## Installation

### Option 1: Local Development

```bash
claude --plugin-dir ~/.claude/plugins/lightning
```

### Option 2: Add to Marketplace

Add to your marketplace's `manifest.json`, then:

```bash
/plugin install lightning
```

## Skills

| Command | Purpose |
|---------|---------|
| `/lightning:setup` | Install Agent Lightning, create directories |
| `/lightning:trace start <name>` | Start recording a session |
| `/lightning:trace stop` | Stop and save the trace |
| `/lightning:trace status` | Check if tracing is active |
| `/lightning:emit reward <value> <reason>` | Add training signal |
| `/lightning:emit annotate <label> <desc>` | Label a segment |
| `/lightning:analyze` | Analyze traces for patterns |
| `/lightning:optimize` | Run APO training |

## Agents

| Agent | Purpose |
|-------|---------|
| `lightning-analyst` | Analyze traces, compute stats, generate reports |
| `lightning-trainer` | Execute APO training workflows |

## Quick Start

### 1. Setup

```bash
/lightning:setup
```

### 2. Collect Traces

```bash
/lightning:trace start feature-auth
# ... work on task ...
/lightning:emit reward 0.9 "Clean implementation"
/lightning:trace stop
```

Repeat for at least 10 traces.

### 3. Analyze

```bash
/lightning:analyze
```

### 4. Optimize

```bash
/lightning:optimize
```

## Directory Structure

```
.omc/lightning/
├── config.json           # Configuration
├── traces/
│   ├── active/           # Currently recording
│   └── completed/        # Finished traces
├── resources/            # Versioned prompts
└── reports/              # Analysis reports
```

## Reward Values

| Value | Meaning |
|-------|---------|
| 1.0 | Perfect |
| 0.8 | Good |
| 0.5 | Acceptable |
| 0.0 | Neutral |
| -0.5 | Poor |
| -1.0 | Bad |

## Common Labels

| Label | Use For |
|-------|---------|
| `good_practice` | Exemplary code |
| `user_correction` | User had to correct agent |
| `first_try` | Got it right first time |
| `iteration` | Required multiple attempts |

## Configuration

`.omc/lightning/config.json`:

```json
{
  "apo": {
    "beam_width": 4,
    "depth": 3,
    "minibatch_size": 5,
    "model": "gpt-4o-mini"
  },
  "tracing": {
    "auto_reward": {
      "test_pass": 1.0,
      "test_fail": -0.5
    }
  }
}
```

## License

MIT
