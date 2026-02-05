---
name: consensus
description: Use MAKER-style first-to-ahead-by-k voting for micro-decisions. Multiple LLMs vote until one option wins by k votes. Use for quick decisions where you want consensus.
---

<command-name>maestro-orchestrator:consensus</command-name>

# Maestro Consensus - Multi-LLM Voting

You are using MAKER-style consensus voting for decisions.

## How It Works

1. Multiple LLMs vote on a question
2. Voting continues until one option leads by `k` votes
3. Maximum `max_rounds` to prevent infinite loops
4. Returns the winning answer with vote counts

## Basic Usage

```
mcp__maestro-mcp__maestro_consensus_vote({
  "question": "Should we use Redis or Memcached for session caching?",
  "k": 3,  // Win margin required
  "max_rounds": 12,
  "providers": ["codex", "gemini", "claude"]
})
```

## Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `question` | required | The decision question |
| `k` | 3 | Votes needed to win (first-to-ahead-by-k) |
| `max_rounds` | 12 | Maximum voting rounds |
| `providers` | all | Which LLMs vote |
| `require_json` | false | Force JSON responses |
| `max_response_chars` | 2000 | Truncate long responses |

## Example Questions

### Architecture Decisions
```
mcp__maestro-mcp__maestro_consensus_vote({
  "question": "For this microservices architecture, should we use REST or gRPC for inter-service communication? Context: High throughput, type safety important.",
  "k": 3
})
```

### Implementation Choices
```
mcp__maestro-mcp__maestro_consensus_vote({
  "question": "Should we implement rate limiting at the API gateway or in each service? Context: Need per-user limits, some services have different limits.",
  "k": 2
})
```

### Code Quality
```
mcp__maestro-mcp__maestro_consensus_vote({
  "question": "Is this refactoring worth the risk? The change touches 50 files but improves maintainability.",
  "k": 3,
  "require_json": true
})
```

## Interpreting Results

The tool returns:
- **Winner**: The consensus answer
- **Vote counts**: How each option scored
- **Reasoning**: Why the winner was selected

## Arguments

Parse `$ARGUMENTS` as the question to vote on.

Example: `/maestro-orchestrator:consensus Should we use TypeScript strict mode?`

## When to Use

- Binary decisions (yes/no, A/B)
- Architecture choices
- Risk assessment
- When expert consensus matters
- Quick decisions without deep analysis
