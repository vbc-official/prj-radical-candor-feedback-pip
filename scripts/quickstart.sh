#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="436"
SKILL_SLUG="prj-radical-candor-feedback-pip"
REPO_URL="https://github.com/vbc-official/prj-radical-candor-feedback-pip.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Observed Incidents" "2-4 specific, dated examples of behaviors or missed deliverables."
  printf '  - %s: %s\n' "Expected Standard" "Role scorecard, level expectations, or team norms being missed."
  printf '  - %s: %s\n' "Prior Coaching History" "What feedback has already been given and how the employee responded."
  printf '  - %s: %s\n' "HR / Policy Constraints" "Required PIP duration, documentation rules, and HR review gates."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] SBI Feedback Prep Script for difficult 1:1 conversations."
  printf '%s\n' "2. [ ] Written coaching follow-up summary template."
  printf '%s\n' "3. [ ] Formal PIP document with measurable milestones, manager support plan, and HR sign-off."
  printf '%s\n' "4. [ ] Weekly PIP progress tracker and closure decision template."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
