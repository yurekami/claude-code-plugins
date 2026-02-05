"""
Windows-compatible Lightning Analyzer for trace analysis.
Standalone implementation that doesn't require agentlightning package.
"""

import json
import statistics
from datetime import datetime
from pathlib import Path
from collections import Counter
from typing import Dict, Any, List, Optional


class LightningAnalyzer:
    """Analyze collected traces for patterns and insights."""

    def __init__(self, base_dir: str = ".omc/lightning"):
        self.base_dir = Path(base_dir)
        self.traces_dir = self.base_dir / "traces" / "completed"
        self.reports_dir = self.base_dir / "reports"
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def load_all_traces(self) -> List[Dict[str, Any]]:
        """Load all completed traces."""
        traces = []
        for trace_file in self.traces_dir.glob("*.jsonl"):
            spans = []
            with trace_file.open(encoding="utf-8") as f:
                for line in f:
                    spans.append(json.loads(line))
            traces.append({
                "file": trace_file.name,
                "spans": spans
            })
        return traces

    def analyze_rewards(self, traces: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze reward distribution."""
        rewards = []
        for trace in traces:
            for span in trace["spans"]:
                if span.get("type") == "reward":
                    rewards.append(span["value"])

        if not rewards:
            return {"count": 0, "message": "No rewards found"}

        return {
            "count": len(rewards),
            "mean": round(statistics.mean(rewards), 3),
            "median": round(statistics.median(rewards), 3),
            "stdev": round(statistics.stdev(rewards), 3) if len(rewards) > 1 else 0,
            "min": min(rewards),
            "max": max(rewards),
            "distribution": {
                "excellent": sum(1 for r in rewards if r >= 0.9),
                "good": sum(1 for r in rewards if 0.6 <= r < 0.9),
                "neutral": sum(1 for r in rewards if 0.2 <= r < 0.6),
                "poor": sum(1 for r in rewards if -0.3 <= r < 0.2),
                "bad": sum(1 for r in rewards if r < -0.3)
            }
        }

    def analyze_annotations(self, traces: List[Dict[str, Any]]) -> Dict[str, int]:
        """Analyze annotation labels."""
        labels = Counter()
        for trace in traces:
            for span in trace["spans"]:
                if span.get("type") == "annotation":
                    labels[span["label"]] += 1
        return dict(labels.most_common())

    def analyze_tools(self, traces: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze tool usage patterns."""
        tools = Counter()
        tool_results = {}

        for trace in traces:
            for span in trace["spans"]:
                if span.get("type") == "tool_call":
                    tool = span["tool"]
                    tools[tool] += 1
                    if tool not in tool_results:
                        tool_results[tool] = {"success": 0, "failure": 0}
                    if span.get("result") == "success":
                        tool_results[tool]["success"] += 1
                    else:
                        tool_results[tool]["failure"] += 1

        success_rates = {}
        for tool, counts in tool_results.items():
            total = counts["success"] + counts["failure"]
            if total > 0:
                success_rates[tool] = round(counts["success"] / total, 2)

        return {
            "usage": dict(tools.most_common()),
            "success_rates": success_rates
        }

    def identify_patterns(self, traces: List[Dict[str, Any]]) -> Dict[str, List]:
        """Identify successful and failure patterns."""
        patterns = {
            "high_reward_traces": [],
            "low_reward_traces": [],
            "user_corrections": []
        }

        for trace in traces:
            rewards = [s["value"] for s in trace["spans"] if s.get("type") == "reward"]
            annotations = [s for s in trace["spans"] if s.get("type") == "annotation"]

            if rewards:
                avg_reward = statistics.mean(rewards)
                if avg_reward >= 0.8:
                    patterns["high_reward_traces"].append({
                        "trace": trace["file"],
                        "avg_reward": round(avg_reward, 2)
                    })
                elif avg_reward < 0.3:
                    patterns["low_reward_traces"].append({
                        "trace": trace["file"],
                        "avg_reward": round(avg_reward, 2)
                    })

            corrections = [a for a in annotations if a.get("label") == "user_correction"]
            if corrections:
                patterns["user_corrections"].append({
                    "trace": trace["file"],
                    "count": len(corrections),
                    "descriptions": [c.get("description", "") for c in corrections]
                })

        return patterns

    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive analysis report."""
        traces = self.load_all_traces()

        if not traces:
            return {"error": "No completed traces found"}

        total_spans = sum(len(t["spans"]) for t in traces)

        report = {
            "generated_at": datetime.now().isoformat(),
            "trace_count": len(traces),
            "total_spans": total_spans,
            "apo_ready": len(traces) >= 10,
            "rewards": self.analyze_rewards(traces),
            "annotations": self.analyze_annotations(traces),
            "tools": self.analyze_tools(traces),
            "patterns": self.identify_patterns(traces)
        }

        # Save report
        report_file = self.reports_dir / f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with report_file.open("w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        return report

    def print_summary(self, report: Optional[Dict[str, Any]] = None):
        """Print human-readable summary."""
        if report is None:
            report = self.generate_report()

        if "error" in report:
            print(f"Error: {report['error']}")
            return

        print("=" * 50)
        print("Agent Lightning Trace Analysis")
        print("=" * 50)
        print(f"\nTraces: {report['trace_count']} completed")
        print(f"Total Spans: {report['total_spans']}")
        print(f"APO Ready: {'Yes' if report['apo_ready'] else 'No (need 10+ traces)'}")

        rewards = report.get("rewards", {})
        if rewards.get("count", 0) > 0:
            print(f"\nReward Summary:")
            print(f"  Count: {rewards['count']}")
            print(f"  Mean: {rewards['mean']}")
            print(f"  Range: {rewards['min']} to {rewards['max']}")
            dist = rewards.get("distribution", {})
            print(f"  Distribution: {dist.get('excellent', 0)} excellent, {dist.get('good', 0)} good, "
                  f"{dist.get('neutral', 0)} neutral, {dist.get('poor', 0)} poor, {dist.get('bad', 0)} bad")

        annotations = report.get("annotations", {})
        if annotations:
            print(f"\nTop Annotations:")
            for label, count in list(annotations.items())[:5]:
                print(f"  {label}: {count}")

        tools = report.get("tools", {})
        if tools.get("usage"):
            print(f"\nTool Usage:")
            for tool, count in list(tools["usage"].items())[:5]:
                rate = tools.get("success_rates", {}).get(tool, "N/A")
                print(f"  {tool}: {count} calls ({rate if rate == 'N/A' else f'{rate*100:.0f}%'} success)")

        patterns = report.get("patterns", {})
        if patterns.get("user_corrections"):
            print(f"\nUser Corrections: {len(patterns['user_corrections'])} traces with corrections")

        print(f"\nReport saved to: {self.reports_dir}")
        print("=" * 50)


if __name__ == "__main__":
    analyzer = LightningAnalyzer()
    analyzer.print_summary()
