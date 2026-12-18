# Delivering Direct, Kind Feedback and Fair Performance Improvement Plans (Góp ý thẳng thắn, nhân văn và xây dựng kế hoạch cải thiện hiệu suất PIP)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-radical-candor-feedback-pip` | **License:** MIT

- **EN:** Guides managers through delivering clear, behavior-based feedback using SBI/Radical Candor and designing fair, legally sound Performance Improvement Plans (PIPs) when coaching fails.
- **VI:** **Góp ý thẳng thắn, nhân văn và xây dựng kế hoạch cải thiện hiệu suất PIP** - Hướng dẫn quản lý phản hồi dựa trên hành vi theo mô hình SBI và Radical Candor, đồng thời thiết kế kế hoạch cải thiện hiệu suất PIP công bằng, chặt chẽ về pháp lý.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Delivering Direct, Kind Feedback and Fair Performance Improvement Plans** (**Góp ý thẳng thắn, nhân văn và xây dựng kế hoạch cải thiện hiệu suất PIP**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Addressing recurring performance, reliability, or behavioral gaps before they damage team morale.
- Preparing a difficult feedback conversation where a manager feels tempted to sugarcoat or avoid the issue.
- Structuring a formal 30-60 day PIP with objective milestones, support commitments, and HR alignment.

**Sample Prompts (EN / VI):**
- *"Use `prj-radical-candor-feedback-pip` to execute Delivering Direct, Kind Feedback and Fair Performance Improvement Plans for my current project."*
- *"Áp dụng skill `prj-radical-candor-feedback-pip` (Góp ý thẳng thắn, nhân văn và xây dựng kế hoạch cải thiện hiệu suất PIP) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Delivering Direct, Kind Feedback and Fair Performance Improvement Plans."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Care personally and challenge directly: withholding tough feedback is neither kind nor fair to the employee.
- Focus strictly on observable behaviors and measurable outcomes (SBI: Situation-Behavior-Impact), never personality traits.
- A PIP must be a genuine, transparent opportunity to succeed with clear pass/fail criteria - never a surprise ambush.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Observed Incidents** | 2-4 specific, dated examples of behaviors or missed deliverables. |
| **Expected Standard** | Role scorecard, level expectations, or team norms being missed. |
| **Prior Coaching History** | What feedback has already been given and how the employee responded. |
| **HR / Policy Constraints** | Required PIP duration, documentation rules, and HR review gates. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Observed Incidents": "<2-4 specific, dated examples of behaviors or mis>",
  "Expected Standard": "<Role scorecard, level expectations, or team norm>",
  "Prior Coaching History": "<What feedback has already been given and how the>",
  "HR / Policy Constraints": "<Required PIP duration, documentation rules, and >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Document Evidence Using the SBI Framework
  - Write down Situation (when/where), Behavior (exact observable action or omission), and Impact (effect on team, customer, or delivery).
  - Strip out assumptions about intent or character (e.g., 'you don't care').

### Step 2: Deliver Direct Coaching Feedback First
  - Hold a private 1:1 conversation within 48 hours of an incident; state the gap clearly without wrapping it in a 'compliment sandwich'.
  - Co-create 1-2 immediate behavioral adjustments and set a 2-week check-in date.

### Step 3: Assess Escalation to a Formal PIP
  - If gaps persist after documented informal coaching, partner with HR to review evidence and confirm role-fit.
  - Determine the PIP window (typically 30, 45, or 60 days) appropriate to the role's feedback cycle.

### Step 4: Draft an Objective, Achievable PIP Document
  - List 2-4 specific, measurable performance goals with target dates and objective verification criteria.
  - Document manager support commitments (weekly check-ins, training, cleared blockers) alongside clear consequences if goals are not met.

### Step 5: Execute Weekly Written Check-Ins Through Completion
  - Meet weekly to review evidence against each PIP milestone and send a brief written recap after every meeting.
  - Close the PIP formally at the end date with one of two outcomes: Successful Completion or Transition/Separation.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- SBI Formula: Situation (Date/Context) + Behavior (Observable Fact) + Impact (Business/Team Effect).
- No-Surprise Rule: no employee should ever enter a formal PIP without prior documented verbal/written coaching on the exact same gaps.
- PIP Goal Rule: every PIP criterion must be binary or quantitatively measurable (zero subjective 'show better attitude' clauses).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using the 'feedback sandwich' (praise-criticism-praise), which leaves the employee confused about how serious the issue is.
- [!] Writing impossible PIP targets designed to force failure rather than test whether the person can meet the role bar.
- [!] Failing to send written summaries after coaching conversations, leaving zero record if HR escalation becomes necessary.

### Verification Checklist
- [ ] SBI Feedback Prep Script for difficult 1:1 conversations.
- [ ] Written coaching follow-up summary template.
- [ ] Formal PIP document with measurable milestones, manager support plan, and HR sign-off.
- [ ] Weekly PIP progress tracker and closure decision template.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-radical-candor-feedback-pip.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-radical-candor-feedback-pip` (Windows) or `~/.gemini/config/plugins/prj-radical-candor-feedback-pip` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-radical-candor-feedback-pip/` into `.agents/skills/prj-radical-candor-feedback-pip` or `.claude/skills/prj-radical-candor-feedback-pip`.

### Repository Layout / Cấu trúc tệp
```text
prj-radical-candor-feedback-pip/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-radical-candor-feedback-pip/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
