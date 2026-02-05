---
name: ensemble
description: Generate multiple solution candidates using different LLMs, then select the best one. Use for critical decisions where you want multiple perspectives and the best outcome.
---

<command-name>maestro-orchestrator:ensemble</command-name>

# Maestro Ensemble - Multi-LLM Generation & Selection

You are orchestrating ensemble generation where multiple LLMs produce candidates and the best is selected.

## Workflow

1. **Generate**: Multiple LLMs produce solution candidates
2. **Evaluate**: Test results, lint results collected
3. **Select**: Judge selects best candidate

## Step 1: Generate Candidates

```
mcp__maestro-mcp__maestro_ensemble_generate({
  "task": "Implement a retry mechanism with exponential backoff",
  "providers": ["codex", "gemini", "claude"],
  "n_per_provider": 1,
  "context_files": ["src/api.ts"],
  "context_facts": ["Must handle network timeouts", "Max 5 retries"]
})
```

This returns multiple candidates from different LLMs.

## Step 2: Select Best Candidate

After gathering candidates (and optionally running tests/lint):

```
mcp__maestro-mcp__maestro_select_best({
  "candidates": [
    {"provider": "codex", "content": "...code..."},
    {"provider": "gemini", "content": "...code..."},
    {"provider": "claude", "content": "...code..."}
  ],
  "mode": "tests_first",  // or "llm_judge", "hybrid"
  "criteria": ["correctness", "readability", "performance"],
  "test_results": [...],  // optional
  "lint_results": [...]   // optional
})
```

## Selection Modes

| Mode | Description | Best For |
|------|-------------|----------|
| `tests_first` | Prioritizes passing tests | Code with test suites |
| `llm_judge` | LLM evaluates candidates | No tests available |
| `hybrid` | Combines tests + LLM judgment | Best overall quality |

## Complete Ensemble Flow

1. Define the task clearly with context
2. Call `maestro_ensemble_generate` with multiple providers
3. Run tests on each candidate (if applicable)
4. Call `maestro_select_best` with candidates and results
5. Apply the winning solution

## Arguments

Parse `$ARGUMENTS` as the task description for ensemble generation.

Example: `/maestro-orchestrator:ensemble Implement a rate limiter with sliding window`

## When to Use

- Critical code that must be correct
- Complex algorithms with multiple valid approaches
- When you want the best solution, not just a solution
- Performance-critical implementations
