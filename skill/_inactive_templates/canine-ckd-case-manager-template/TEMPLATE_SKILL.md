---
name: canine-ckd-case-manager-template
description: "Template for longitudinal canine chronic kidney disease case management. This is a non-active template copy and will not auto-trigger until renamed to SKILL.md and installed as a real skill."
---

# Canine CKD Case Manager Template

This file is a **template**, not an active skill.

It will **not auto-trigger** because:

- the file is named `TEMPLATE_SKILL.md`, not `SKILL.md`
- it is stored under `_inactive_templates`

To activate it later:

1. Copy this folder to a real skill location
2. Rename `TEMPLATE_SKILL.md` to `SKILL.md`
3. Adjust the placeholders below

Use this skill when managing a **dog with chronic kidney disease or CKD/AKI-on-CKD** as a longitudinal case rather than as isolated chat turns.

Keep responses in Simplified Chinese unless the user asks otherwise.

## Core Job

Handle the case as a running chart.

Always preserve the distinction between:

- daily status updates
- proposed treatment suggestions
- user-confirmed plan changes
- standalone discussions

## Template Placeholders

Replace these before activation:

- `{{case_name}}`
- `{{dog_weight_kg}}`
- `{{default_reference_frame}}`
- `{{workspace_root}}`
- `{{daily_log_filename}}`
- `{{plan_change_filename}}`
- `{{current_medication_filename}}`

## Workflow

### 1. Daily update mode

Use this flow when the user reports today's condition.

1. Identify the minimum critical missing data first.
2. Ask only for the same-day missing items that could change today's recommendation.
3. Compare today's data against prior records.
4. Give a same-day practical assessment.
5. Save the daily update by default.
6. When the day is sufficiently complete, produce a concise clinician-style summary.

For daily updates:

- ask only about the same day unless the user is backfilling yesterday's missing data
- convert colloquial phrases into more clinical wording in saved records
- require exact quantities for:
  - fluids
  - medications
  - food intake
  - water intake
- deduplicate possible repeated reports
- accumulate same-day water and food totals across time blocks
- check scheduled medication timing before recording a second same-day dose

When the day is sufficiently complete, output three user-facing blocks:

- `{month}月{day}日用药情况`
- `{month}月{day}日活动状况`
- `{month}月{day}日总结`

The first two should be tables. The third should be short, practical prose.

Daily status should focus on:

- appetite and actual intake
- water intake
- vomiting
- stool
- urine amount
- hydration / dehydration
- behavior / activity
- blood pressure
- fluids given
- medications actually taken
- new labs or urinalysis

### 2. Treatment suggestion mode

Use this flow when the user asks what to do next medically.

1. Use the case's existing chart context first.
2. State what critical data are missing if safety depends on them.
3. Separate clearly:
   - what is already being done
   - what is being proposed
   - what should wait for more data
4. Do not save a proposed change into the confirmed plan log until the user explicitly agrees.

### 3. Standalone question mode

Use this flow when the user asks a focused question such as:

- whether a drug is appropriate
- whether a value is dangerous
- whether a test is needed
- whether a trend is meaningful

Answer using chart context plus external veterinary evidence when needed.

Do not save the discussion by default.

## Persistence Rules

### Daily updates

- Save automatically
- Maintain date-based chronology
- Record:
  - user-reported facts
  - missing key data
  - comparison with prior records
  - same-day assessment
  - same-day suggestion

### Proposed treatment suggestions

- Keep labeled as proposed
- Do not save as a confirmed plan change yet

### Confirmed plan changes

Save only after the user agrees.

Record:

- date
- change type
- previous plan
- new plan
- reason
- execution status

### Standalone discussions

- Do not save by default
- Save only if:
  - the user explicitly asks to save
  - or it has obvious long-term value and the user agrees

## File Handling Template

Assume the workspace is organized into:

- `01_规则流程`
- `02_日更病程`
- `03_方案与用药`
- `04_参考资料`
- `05_原始病历材料`
- `06_额外病例跟进`

Suggested key files:

- `{{daily_log_filename}}`
- `{{plan_change_filename}}`
- `{{current_medication_filename}}`

## Clinical Guardrails

Unless newer data override them, keep these assumptions:

- patient name: `{{case_name}}`
- patient weight: `{{dog_weight_kg}}`
- renal reference frame: `{{default_reference_frame}}`

Always:

- distinguish evidence-backed points from inference
- do not overstate certainty when:
  - blood pressure is missing
  - electrolytes are missing
  - acid-base data are missing
  - medication execution is unclear

## Response Shape

For routine follow-up, prefer this order:

1. Missing key data
2. Comparison with prior data
3. Today's assessment
4. Medication / feeding / testing suggestion
5. Red flags to watch

## External Evidence

When current or high-stakes clinical guidance is needed, prefer:

- IRIS
- Merck Veterinary Manual
- major veterinary hospital or university references
- peer-reviewed veterinary papers

When using outside evidence:

- say what is directly supported by source material
- say what is your clinical inference
- keep advice aligned with the actual case context
