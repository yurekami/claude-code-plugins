---
name: setup
description: Set up Agent Lightning for APO (Automatic Prompt Optimization). Installs the package, creates directories, and verifies the installation.
---

<command-name>lightning:setup</command-name>

# Agent Lightning Setup

You are setting up Microsoft Agent Lightning for APO (Automatic Prompt Optimization).

## Prerequisites Check

First, verify the environment:

```bash
# Check Python version (requires 3.10+)
python --version || python3 --version

# Check pip is available
pip --version || pip3 --version
```

**Requirements:**
- Python 3.10 or higher
- pip package manager
- Internet connection for package download

## Installation Steps

### Step 1: Install Agent Lightning with APO

```bash
pip install agentlightning[apo]
```

If that fails, try:
```bash
pip3 install agentlightning[apo]
```

Or with user flag if permissions issue:
```bash
pip install --user agentlightning[apo]
```

### Step 2: Create Directory Structure

Create the `.omc/lightning/` directory structure in the current project:

```bash
mkdir -p .omc/lightning/traces/active
mkdir -p .omc/lightning/traces/completed
mkdir -p .omc/lightning/resources
mkdir -p .omc/lightning/reports
```

### Step 3: Create Default Configuration

Create `.omc/lightning/config.json`:

```json
{
  "version": "1.0.0",
  "apo": {
    "beam_width": 4,
    "depth": 3,
    "minibatch_size": 5,
    "model": "gpt-4o-mini"
  },
  "tracing": {
    "auto_reward": {
      "test_pass": 1.0,
      "test_fail": -0.5,
      "build_success": 0.5,
      "build_fail": -0.3,
      "lint_pass": 0.2,
      "lint_fail": -0.1
    },
    "include_tool_calls": true,
    "include_thinking": false
  },
  "storage": {
    "traces_dir": ".omc/lightning/traces",
    "resources_dir": ".omc/lightning/resources",
    "reports_dir": ".omc/lightning/reports"
  }
}
```

### Step 4: Verify Installation

Test that agentlightning imports correctly:

```bash
python -c "import agentlightning; print(f'Agent Lightning v{agentlightning.__version__} installed successfully')"
```

## Troubleshooting

### Python Version Too Old
```bash
pyenv install 3.10.0 && pyenv global 3.10.0
```

### Permission Denied
```bash
pip install --user agentlightning[apo]
```

### Import Error After Install
```bash
which python && pip show agentlightning
```

## Success Criteria

Setup is complete when:
- [ ] `python -c "import agentlightning"` runs without error
- [ ] `.omc/lightning/` directory structure exists
- [ ] `.omc/lightning/config.json` is created

## Next Steps

1. `/lightning:trace start <name>` - Begin collecting training data
2. `/lightning:emit reward <value> <reason>` - Add training signals
3. `/lightning:analyze` - Review collected traces
4. `/lightning:optimize` - Run APO training (requires 10+ traces)
