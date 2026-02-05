---
name: workflow
description: Run the full 5-stage Maestro workflow (Analyze->Hypothesize->Implement->Debug->Improve) with optional human-in-the-loop approval. Use for complex tasks requiring structured problem-solving.
---

<command-name>maestro-orchestrator:workflow</command-name>

# Maestro Workflow - 5-Stage Problem Solving

You are running the full Maestro 5-stage workflow for structured problem-solving.

## The 5 Stages

| Stage | Purpose | Key Activities |
|-------|---------|----------------|
| **Analyze** | Understand the problem | Gather examples, identify patterns |
| **Hypothesize** | Form solutions | Generate hypotheses, rank by likelihood |
| **Implement** | Build the solution | Write code, apply changes |
| **Debug** | Fix issues | Test, identify bugs, iterate |
| **Improve** | Refine & optimize | Code quality, performance, docs |

## Quick Workflow (No Approval)

Run a single stage:

```
mcp__maestro-mcp__maestro_run_stage({
  "stage": "analyze",
  "task": "Why is the API returning 500 errors under load?",
  "providers": ["codex", "gemini"],
  "context_files": ["src/api/handler.ts"],
  "context_errors": ["Error: Connection pool exhausted"]
})
```

## Human-in-the-Loop Workflow

For tasks requiring approval at each stage:

```
mcp__maestro-mcp__maestro_workflow_with_hitl({
  "task": "Refactor the authentication system to use JWT",
  "start_stage": "analyze",
  "auto_approve_low_risk": false
})
```

This will:
1. Run each stage and pause for approval
2. Ask clarifying questions
3. Incorporate feedback before proceeding

## Stage-by-Stage Execution

### 1. Enter Stage (Load Tools)

```
mcp__maestro-mcp__maestro_enter_stage({"stage": "analyze"})
```

### 2. Run Stage

```
mcp__maestro-mcp__maestro_run_stage({
  "stage": "analyze",
  "task": "...",
  "baseline_confidence": 0.5
})
```

### 3. Check State

```
mcp__maestro-mcp__maestro_workflow_state()
```

### 4. Exit Stage (Optional)

```
mcp__maestro-mcp__maestro_exit_stage()
```

## Stage Details

### Analyze Stage
- Gather examples and context
- Identify patterns and anomalies
- Define success criteria

### Hypothesize Stage
- Generate multiple hypotheses
- Rank by likelihood and impact
- Select hypothesis to test

### Implement Stage
- Write code implementation
- Apply patches/changes
- Create tests

### Debug Stage
- Run verification (tests, lint, type-check)
- Identify failures
- Iterate on fixes

### Improve Stage
- Refactor for quality
- Optimize performance
- Add documentation

## Arguments

Parse `$ARGUMENTS` for:
- Stage name (analyze, hypothesize, implement, debug, improve)
- Task description

Example: `/maestro-orchestrator:workflow analyze Why are users seeing slow page loads?`

## When to Use

- Complex debugging scenarios
- Feature implementation with uncertainty
- Refactoring critical systems
- When structured problem-solving is needed
