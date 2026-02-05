# Claude Code Plugins

Custom plugins for Claude Code extending functionality with multi-LLM orchestration and APO (Automatic Prompt Optimization).

## Plugins

### Lightning

Agent Lightning integration for session tracing and APO training.

**Features:**
- Session tracing (prompts, responses, tool calls)
- Reward emission for training signals
- Trace analysis and pattern detection
- Windows-compatible standalone tracer

**Skills:**
- `/lightning:setup` - Install and configure
- `/lightning:trace` - Start/stop tracing
- `/lightning:emit` - Emit rewards/annotations
- `/lightning:analyze` - Analyze collected traces
- `/lightning:optimize` - Run APO training

### Maestro Orchestrator

Multi-LLM orchestration using Maestro MCP with 5-stage workflow.

**Features:**
- Consult external LLMs (Codex, Gemini, Claude)
- Ensemble generation with best-selection
- MAKER-style consensus voting
- 5-stage workflow (Analyze→Hypothesize→Implement→Debug→Improve)

**Skills:**
- `/maestro-orchestrator:consult` - Get second opinions
- `/maestro-orchestrator:ensemble` - Multi-LLM generation
- `/maestro-orchestrator:workflow` - 5-stage problem solving
- `/maestro-orchestrator:consensus` - Multi-LLM voting
- `/maestro-orchestrator:analyze` - Quick analysis
- `/maestro-orchestrator:debug` - Structured debugging

## Installation

### Load during development

```bash
claude --plugin-dir ./lightning --plugin-dir ./maestro-orchestrator
```

### Copy to Claude plugins directory

```bash
cp -r lightning ~/.claude/plugins/
cp -r maestro-orchestrator ~/.claude/plugins/
```

## Requirements

- Claude Code v1.0.33+
- For Lightning APO: Python 3.10+, `pip install agentlightning[apo]` (Linux/WSL only)
- For Maestro: Maestro MCP server configured

## Windows Compatibility

The Lightning plugin includes Windows-compatible standalone Python modules:
- `tracer.py` - Session tracing without Unix dependencies
- `analyzer.py` - Trace analysis without Unix dependencies

Note: Full APO training requires Linux/WSL due to gunicorn dependency.

## License

MIT
