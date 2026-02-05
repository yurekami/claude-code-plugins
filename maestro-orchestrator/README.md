# Maestro Orchestrator Plugin

Multi-LLM orchestration with measured coordination using Maestro MCP. Implements the 5-stage workflow (Analyze→Hypothesize→Implement→Debug→Improve) with ensemble generation and consensus voting.

## Features

- **Multi-LLM Consultation**: Get perspectives from Codex, Gemini, and Claude
- **Ensemble Generation**: Generate multiple solution candidates and select the best
- **Consensus Voting**: MAKER-style voting for quick decisions
- **5-Stage Workflow**: Structured problem-solving with human-in-the-loop support
- **Role-Based Prompting**: Specialized roles (analyst, debugger, implementer, etc.)

## Prerequisites

- Claude Code v1.0.33+
- Maestro MCP server configured and running

## Installation

### Option 1: Local Development

```bash
claude --plugin-dir ~/.claude/plugins/maestro-orchestrator
```

### Option 2: Add to Marketplace

Add this plugin to your marketplace's `manifest.json`, then install:

```bash
/plugin install maestro-orchestrator
```

## Skills

| Skill | Command | Description |
|-------|---------|-------------|
| Consult | `/maestro-orchestrator:consult` | Consult external LLMs for second opinions |
| Ensemble | `/maestro-orchestrator:ensemble` | Generate multiple candidates, select best |
| Workflow | `/maestro-orchestrator:workflow` | Run 5-stage problem-solving workflow |
| Consensus | `/maestro-orchestrator:consensus` | Multi-LLM voting for decisions |
| Analyze | `/maestro-orchestrator:analyze` | Quick analysis stage |
| Debug | `/maestro-orchestrator:debug` | Structured debugging with verification |

## Agents

| Agent | Purpose |
|-------|---------|
| `maestro-coordinator` | Orchestrates multi-LLM workflows |
| `maestro-judge` | Evaluates and selects best candidates |

## Quick Start

### Get a Second Opinion

```
/maestro-orchestrator:consult codex How should I structure this API?
```

### Generate Best Solution

```
/maestro-orchestrator:ensemble Implement a rate limiter with sliding window
```

### Make a Decision

```
/maestro-orchestrator:consensus Should we use Redis or Memcached for caching?
```

### Start Structured Debugging

```
/maestro-orchestrator:debug Fix the intermittent 500 errors
```

## The 5-Stage Workflow

```
Analyze → Hypothesize → Implement → Debug → Improve
```

### 1. Analyze
Gather examples, identify patterns, define success criteria.

### 2. Hypothesize
Form solutions, rank by likelihood, select hypothesis to test.

### 3. Implement
Write code, apply changes, create tests.

### 4. Debug
Run verification, identify failures, iterate on fixes.

### 5. Improve
Refactor for quality, optimize performance, add documentation.

## Available Providers

| Provider | Best For |
|----------|----------|
| `codex` | Code generation, programming |
| `gemini` | Large context, multimodal |
| `claude` | Reasoning, analysis, writing |

## Available Roles

| Role | Expertise |
|------|-----------|
| `example_analyst` | Pattern recognition |
| `hypothesis_scientist` | Hypothesis testing |
| `implementer` | Code implementation |
| `debugger` | Bug finding/fixing |
| `refiner` | Code quality |
| `judge` | Solution evaluation |

## Example: Full Workflow

```bash
# Start with analysis
/maestro-orchestrator:analyze Why is the checkout failing for some users?

# Form hypotheses
/maestro-orchestrator:workflow hypothesize Checkout failure investigation

# Implement fix
/maestro-orchestrator:ensemble Fix the race condition in payment processing

# Verify fix
/maestro-orchestrator:debug Verify the checkout fix works

# Get consensus on approach
/maestro-orchestrator:consensus Should we add retry logic or fix the root cause?
```

## Configuration

The plugin uses the Maestro MCP server. Ensure it's configured in your `.mcp.json`:

```json
{
  "mcpServers": {
    "maestro-mcp": {
      "command": "uvx",
      "args": ["maestro-mcp"]
    }
  }
}
```

## License

MIT
