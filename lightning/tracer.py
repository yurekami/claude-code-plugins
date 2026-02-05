"""
Windows-compatible Lightning Tracer for APO (Automatic Prompt Optimization)
Standalone implementation that doesn't require agentlightning package.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any, List
from dataclasses import dataclass, asdict
import threading

@dataclass
class Span:
    """A single span in a trace."""
    type: str
    timestamp: str
    content: Optional[str] = None
    role: Optional[str] = None
    tool: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = None
    result: Optional[str] = None
    value: Optional[float] = None
    reason: Optional[str] = None
    label: Optional[str] = None
    description: Optional[str] = None
    tokens: Optional[int] = None
    auto: Optional[bool] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict, excluding None values."""
        return {k: v for k, v in asdict(self).items() if v is not None}


class LightningTracer:
    """Windows-compatible session tracer for APO training data collection."""

    _instance: Optional['LightningTracer'] = None
    _lock = threading.Lock()

    def __init__(self, base_dir: str = ".omc/lightning"):
        self.base_dir = Path(base_dir)
        self.traces_dir = self.base_dir / "traces"
        self.active_dir = self.traces_dir / "active"
        self.completed_dir = self.traces_dir / "completed"
        self.current_file = self.active_dir / ".current"

        self._trace_id: Optional[str] = None
        self._trace_file: Optional[Path] = None
        self._ensure_dirs()

    def _ensure_dirs(self):
        """Create required directories."""
        self.active_dir.mkdir(parents=True, exist_ok=True)
        self.completed_dir.mkdir(parents=True, exist_ok=True)

    @classmethod
    def get_instance(cls, base_dir: str = ".omc/lightning") -> 'LightningTracer':
        """Get singleton instance."""
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls(base_dir)
            return cls._instance

    @classmethod
    def current(cls) -> Optional['LightningTracer']:
        """Get current active tracer or None."""
        return cls._instance

    def start(self, name: str = "session") -> str:
        """Start a new trace session."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self._trace_id = f"{timestamp}_{name}"
        self._trace_file = self.active_dir / f"{self._trace_id}.jsonl"

        # Write metadata span
        metadata = {
            "type": "metadata",
            "trace_id": self._trace_id,
            "started_at": datetime.now().isoformat(),
            "name": name
        }
        self._write_span(metadata)

        # Save current trace pointer
        current_data = {
            "trace_id": self._trace_id,
            "file": str(self._trace_file),
            "started_at": datetime.now().isoformat()
        }
        self.current_file.write_text(json.dumps(current_data, indent=2))

        return self._trace_id

    def stop(self) -> Optional[str]:
        """Stop current trace and move to completed."""
        if not self._trace_id or not self._trace_file:
            return None

        # Write completion metadata
        completion = {
            "type": "metadata",
            "completed_at": datetime.now().isoformat()
        }
        self._write_span(completion)

        # Move to completed
        completed_file = self.completed_dir / self._trace_file.name
        self._trace_file.rename(completed_file)

        # Clean up current pointer
        if self.current_file.exists():
            self.current_file.unlink()

        trace_id = self._trace_id
        self._trace_id = None
        self._trace_file = None

        return trace_id

    def status(self) -> Optional[Dict[str, Any]]:
        """Get current trace status."""
        if not self.current_file.exists():
            return None

        data = json.loads(self.current_file.read_text())
        trace_file = Path(data["file"])
        if trace_file.exists():
            data["span_count"] = sum(1 for _ in trace_file.open())
        return data

    def _write_span(self, span: Dict[str, Any]):
        """Write a span to the current trace file."""
        if self._trace_file:
            with self._trace_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps(span) + "\n")

    def record_prompt(self, content: str, role: str = "user"):
        """Record a user prompt."""
        span = Span(
            type="prompt",
            timestamp=datetime.now().isoformat(),
            content=content,
            role=role
        )
        self._write_span(span.to_dict())

    def record_response(self, content: str, tokens: Optional[int] = None):
        """Record an assistant response."""
        span = Span(
            type="response",
            timestamp=datetime.now().isoformat(),
            content=content,
            role="assistant",
            tokens=tokens
        )
        self._write_span(span.to_dict())

    def record_tool_call(self, tool: str, parameters: Dict[str, Any], result: str = "success"):
        """Record a tool call."""
        span = Span(
            type="tool_call",
            timestamp=datetime.now().isoformat(),
            tool=tool,
            parameters=parameters,
            result=result
        )
        self._write_span(span.to_dict())

    def emit_reward(self, value: float, reason: str, auto: bool = False):
        """Emit a reward signal (-1.0 to 1.0)."""
        if not -1.0 <= value <= 1.0:
            raise ValueError("Reward value must be between -1.0 and 1.0")

        span = Span(
            type="reward",
            timestamp=datetime.now().isoformat(),
            value=value,
            reason=reason,
            auto=auto if auto else None
        )
        self._write_span(span.to_dict())

    def annotate(self, label: str, description: str):
        """Add an annotation label."""
        span = Span(
            type="annotation",
            timestamp=datetime.now().isoformat(),
            label=label,
            description=description
        )
        self._write_span(span.to_dict())

    def list_completed(self) -> List[Path]:
        """List completed trace files."""
        return list(self.completed_dir.glob("*.jsonl"))

    def load_trace(self, trace_file: Path) -> List[Dict[str, Any]]:
        """Load spans from a trace file."""
        spans = []
        with trace_file.open(encoding="utf-8") as f:
            for line in f:
                spans.append(json.loads(line))
        return spans


# Convenience functions
def start_trace(name: str = "session") -> str:
    """Start a new trace session."""
    return LightningTracer.get_instance().start(name)

def stop_trace() -> Optional[str]:
    """Stop current trace."""
    tracer = LightningTracer.current()
    return tracer.stop() if tracer else None

def trace_status() -> Optional[Dict[str, Any]]:
    """Get current trace status."""
    tracer = LightningTracer.current()
    return tracer.status() if tracer else None

def emit_reward(value: float, reason: str):
    """Emit a reward to current trace."""
    tracer = LightningTracer.current()
    if tracer:
        tracer.emit_reward(value, reason)

def annotate(label: str, description: str):
    """Add annotation to current trace."""
    tracer = LightningTracer.current()
    if tracer:
        tracer.annotate(label, description)


if __name__ == "__main__":
    # Test the tracer
    tracer = LightningTracer.get_instance()

    print("Starting trace...")
    trace_id = tracer.start("test-session")
    print(f"Trace ID: {trace_id}")

    print("Recording spans...")
    tracer.record_prompt("Hello, how do I implement a rate limiter?")
    tracer.record_response("I'll help you implement a rate limiter using the token bucket algorithm...")
    tracer.record_tool_call("Edit", {"file_path": "src/rate_limiter.py", "old_string": "...", "new_string": "..."}, "success")
    tracer.emit_reward(0.8, "Good implementation")
    tracer.annotate("good_practice", "Used appropriate algorithm")

    print("Status:", tracer.status())

    print("Stopping trace...")
    tracer.stop()

    print("Completed traces:", tracer.list_completed())
