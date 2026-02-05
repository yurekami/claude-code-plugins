---
name: consult
description: Consult external LLMs (Codex, Gemini, Claude) as sub-agents for second opinions, alternative approaches, or specialized analysis. Use when you want diverse perspectives on a problem.
---

<command-name>maestro-orchestrator:consult</command-name>

# Maestro Consult - External LLM Consultation

You are consulting external LLMs as sub-agents using the Maestro MCP.

## Available Providers

| Provider | Best For |
|----------|----------|
| `codex` | Code generation, programming tasks |
| `gemini` | Large context analysis, multimodal |
| `claude` | Reasoning, analysis, writing |

## Usage

### Basic Consultation

```
mcp__maestro-mcp__maestro_consult({
  "prompt": "Your question or task here",
  "provider": "codex"  // or "gemini", "claude"
})
```

### With Context

```
mcp__maestro-mcp__maestro_consult({
  "prompt": "Analyze this code for performance issues",
  "provider": "gemini",
  "context_files": ["src/main.ts", "src/utils.ts"],
  "context_facts": ["This is a high-traffic API endpoint"],
  "context_errors": ["Timeout errors occur under load"]
})
```

### Role-Based Consultation

For specialized perspectives, use role-based consultation:

```
mcp__maestro-mcp__maestro_consult_with_role({
  "prompt": "What could cause this race condition?",
  "provider": "codex",
  "role": "debugger"  // or "example_analyst", "hypothesis_scientist", "implementer", "refiner", "judge"
})
```

## Available Roles

| Role | Expertise |
|------|-----------|
| `example_analyst` | Pattern recognition, example analysis |
| `hypothesis_scientist` | Forming and testing hypotheses |
| `implementer` | Code implementation |
| `debugger` | Finding and fixing bugs |
| `refiner` | Code quality and optimization |
| `judge` | Evaluating solutions |

## Arguments

Parse `$ARGUMENTS` for:
- Provider selection: `codex`, `gemini`, `claude`
- The prompt/question to ask

Example: `/maestro-orchestrator:consult codex How should I structure this API?`

## When to Use

- Need a second opinion on an approach
- Want diverse perspectives on a problem
- Need specialized analysis (security, performance, etc.)
- Comparing different implementation strategies
