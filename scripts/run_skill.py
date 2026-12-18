#!/usr/bin/env python3
"""Python runner and input validator for prj-radical-candor-feedback-pip."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "436",
  "slug": "prj-radical-candor-feedback-pip",
  "title": "Delivering Direct, Kind Feedback and Fair Performance Improvement Plans",
  "description": "Guides managers through delivering clear, behavior-based feedback using SBI/Radical Candor and designing fair, legally sound Performance Improvement Plans (PIPs) when coaching fails.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Observed Incidents",
      "detail": "2-4 specific, dated examples of behaviors or missed deliverables."
    },
    {
      "field": "Expected Standard",
      "detail": "Role scorecard, level expectations, or team norms being missed."
    },
    {
      "field": "Prior Coaching History",
      "detail": "What feedback has already been given and how the employee responded."
    },
    {
      "field": "HR / Policy Constraints",
      "detail": "Required PIP duration, documentation rules, and HR review gates."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Document Evidence Using the SBI Framework",
      "actions": [
        "Write down Situation (when/where), Behavior (exact observable action or omission), and Impact (effect on team, customer, or delivery).",
        "Strip out assumptions about intent or character (e.g., 'you don't care')."
      ]
    },
    {
      "stepTitle": "Deliver Direct Coaching Feedback First",
      "actions": [
        "Hold a private 1:1 conversation within 48 hours of an incident; state the gap clearly without wrapping it in a 'compliment sandwich'.",
        "Co-create 1-2 immediate behavioral adjustments and set a 2-week check-in date."
      ]
    },
    {
      "stepTitle": "Assess Escalation to a Formal PIP",
      "actions": [
        "If gaps persist after documented informal coaching, partner with HR to review evidence and confirm role-fit.",
        "Determine the PIP window (typically 30, 45, or 60 days) appropriate to the role's feedback cycle."
      ]
    },
    {
      "stepTitle": "Draft an Objective, Achievable PIP Document",
      "actions": [
        "List 2-4 specific, measurable performance goals with target dates and objective verification criteria.",
        "Document manager support commitments (weekly check-ins, training, cleared blockers) alongside clear consequences if goals are not met."
      ]
    },
    {
      "stepTitle": "Execute Weekly Written Check-Ins Through Completion",
      "actions": [
        "Meet weekly to review evidence against each PIP milestone and send a brief written recap after every meeting.",
        "Close the PIP formally at the end date with one of two outcomes: Successful Completion or Transition/Separation."
      ]
    }
  ],
  "rules": [
    "SBI Formula: Situation (Date/Context) + Behavior (Observable Fact) + Impact (Business/Team Effect).",
    "No-Surprise Rule: no employee should ever enter a formal PIP without prior documented verbal/written coaching on the exact same gaps.",
    "PIP Goal Rule: every PIP criterion must be binary or quantitatively measurable (zero subjective 'show better attitude' clauses)."
  ],
  "pitfalls": [
    "Using the 'feedback sandwich' (praise-criticism-praise), which leaves the employee confused about how serious the issue is.",
    "Writing impossible PIP targets designed to force failure rather than test whether the person can meet the role bar.",
    "Failing to send written summaries after coaching conversations, leaving zero record if HR escalation becomes necessary."
  ],
  "checklist": [
    "SBI Feedback Prep Script for difficult 1:1 conversations.",
    "Written coaching follow-up summary template.",
    "Formal PIP document with measurable milestones, manager support plan, and HR sign-off.",
    "Weekly PIP progress tracker and closure decision template."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
