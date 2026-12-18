import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
