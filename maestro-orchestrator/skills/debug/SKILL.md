---
name: debug
description: Debug issues using Maestro's structured approach. Runs verification, identifies failures, and iterates on fixes with multi-LLM support. Use when fixing bugs or troubleshooting.
---

<command-name>maestro-orchestrator:debug</command-name>

# Maestro Debug - Structured Debugging

You are running the Debug stage of the Maestro workflow.

## Purpose

The Debug stage:
1. Runs verification (tests, lint, type-check)
2. Identifies failure patterns
3. Forms fix hypotheses
4. Iterates until passing

## Quick Debug

```
mcp__maestro-mcp__maestro_run_stage({
  "stage": "debug",
  "task": "Fix the failing authentication tests",
  "providers": ["codex", "gemini"],
  "context_files": ["src/auth/login.ts", "tests/auth.test.ts"],
  "context_errors": ["Expected 200, got 401", "Token validation failed"]
})
```

## Run Verification

Execute tests, lint, and type-checking:

```
mcp__maestro-mcp__maestro_verify({
  "commands": [
    {"name": "tests", "cmd": "npm test"},
    {"name": "lint", "cmd": "npm run lint"},
    {"name": "types", "cmd": "npm run type-check"}
  ],
  "parallel": true,
  "stop_on_failure": false
})
```

## Debugger Role Consultation

Get debugging expertise:

```
mcp__maestro-mcp__maestro_consult_with_role({
  "prompt": "This test is failing intermittently. What could cause flaky behavior?",
  "provider": "codex",
  "role": "debugger",
  "context_files": ["tests/api.test.ts"],
  "context_errors": ["Test passed 8/10 runs, failed 2/10"]
})
```

## Debug Workflow

### 1. Enter Debug Stage

```
mcp__maestro-mcp__maestro_enter_stage({"stage": "debug"})
```

### 2. Run Verification

```
mcp__maestro-mcp__maestro_verify({
  "commands": [{"name": "tests", "cmd": "npm test"}]
})
```

### 3. Analyze Failures

Use the debugger role to analyze failures:

```
mcp__maestro-mcp__maestro_consult_with_role({
  "prompt": "Analyze these test failures and suggest fixes",
  "role": "debugger",
  "context_errors": ["...test output..."]
})
```

### 4. Implement Fix

Move to implement stage or apply fix directly.

### 5. Re-verify

Run verification again to confirm fix.

## Red Flag Detection

Check for potential issues:

```
mcp__maestro-mcp__maestro_red_flag_check()
```

This identifies:
- Degradation from baseline
- Repeated failures
- Confidence drops

## Evidence Logging

Log debugging steps for traceability:

```
mcp__maestro-mcp__maestro_log_evidence({
  "stage": "debug",
  "claim": "Race condition in token refresh",
  "evidence": "Test fails when concurrent requests made",
  "evidence_type": "test_result",
  "passed": false
})
```

## Arguments

Parse `$ARGUMENTS` as the issue to debug.

Example: `/maestro-orchestrator:debug Fix the intermittent 500 errors in checkout`

## When to Use

- Tests are failing
- Bugs need investigation
- Intermittent issues
- After implementation to verify correctness
