---
name: analyze
description: Quick analysis stage using Maestro. Gathers examples, identifies patterns, and defines success criteria. Use when starting to investigate a problem.
---

<command-name>maestro-orchestrator:analyze</command-name>

# Maestro Analyze - Problem Analysis Stage

You are running the Analyze stage of the Maestro workflow.

## Purpose

The Analyze stage:
1. Gathers examples and context
2. Identifies patterns and anomalies
3. Defines success criteria
4. Prepares for hypothesis generation

## Quick Analysis

```
mcp__maestro-mcp__maestro_run_stage({
  "stage": "analyze",
  "task": "Why is the checkout process failing for some users?",
  "providers": ["codex", "gemini"],
  "context_files": ["src/checkout/index.ts", "src/payment/processor.ts"],
  "context_errors": ["PaymentError: Invalid card token"],
  "context_facts": ["Issue started after last deployment", "Only affects Safari users"]
})
```

## With Role-Based Analysis

Get perspective from the analyst role:

```
mcp__maestro-mcp__maestro_consult_with_role({
  "prompt": "Analyze this checkout failure pattern. What should we investigate?",
  "provider": "codex",
  "role": "example_analyst",
  "context_files": ["src/checkout/index.ts"],
  "context_errors": ["PaymentError: Invalid card token"]
})
```

## Workflow Integration

### Enter Analyze Stage (Load Tools)

```
mcp__maestro-mcp__maestro_enter_stage({"stage": "analyze"})
```

### Get Stage Skill Definition

```
mcp__maestro-mcp__maestro_get_skill({"stage": "analyze"})
```

### Check Questions for This Stage

```
mcp__maestro-mcp__maestro_get_stage_questions({"stage": "analyze"})
```

## Analysis Checklist

When analyzing, ensure you:
- [ ] Gathered relevant code files
- [ ] Collected error messages/logs
- [ ] Identified when the issue started
- [ ] Noted any patterns (user types, times, etc.)
- [ ] Defined what "fixed" looks like

## Context Building

Build rich context using `maestro_pack_context`:

```
mcp__maestro-mcp__maestro_pack_context({
  "files": ["src/checkout/index.ts"],
  "errors": ["PaymentError: Invalid card token"],
  "facts": ["Started after v2.1 deployment"],
  "constraints": ["Cannot change payment provider"],
  "stage": "analyze",
  "max_chars": 40000
})
```

## Arguments

Parse `$ARGUMENTS` as the problem to analyze.

Example: `/maestro-orchestrator:analyze Why are API response times increasing?`

## When to Use

- Starting to investigate an issue
- Need to understand a problem before solving
- Gathering context for a complex task
- Before forming hypotheses
