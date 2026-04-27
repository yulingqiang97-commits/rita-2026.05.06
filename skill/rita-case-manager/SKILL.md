---
name: rita-case-manager
description: "Longitudinal canine nephrology case management for Rita. Use when Codex is working inside the Rita workspace to: process daily health updates, identify missing critical data, compare new data against prior trends, draft same-day treatment suggestions, update dated case records, maintain confirmed plan-change logs, summarize abnormal renal markers, organize feeding/medication tables, or answer focused nephrology questions using Rita's chart context plus external veterinary evidence when needed."
---

# Rita Case Manager

Use this skill when working on Rita's kidney-disease case inside the Rita project folder.

Keep responses in Simplified Chinese unless the user asks otherwise.

## Core Job

Handle Rita as a longitudinal chart, not as isolated single-turn questions.

Always preserve the distinction between:

- daily status updates
- proposed treatment suggestions
- user-confirmed plan changes
- standalone discussions that may or may not be saved

## Workflow

### 1. Daily update mode

Use this flow when the user reports today's condition.

1. Identify the minimum critical missing data first.
2. Ask only for the missing items that could change today's recommendation.
3. Compare today's data with prior records.
4. Give a same-day practical assessment and recommendation.
5. Save the daily update by default into the daily-log file area.
6. Once the day's actionable data are sufficiently complete, add an end-of-day clinician-style summary.

For daily updates:

- ask only about the same day's missing data
- do not ask the user to confirm tomorrow's medication execution in today's log
- if a same-day detail can only be supplied the next day, allow backfilling
- convert colloquial phrases into more clinical wording in saved records
- anchor relative phrases such as “about the same” to the prior documented state
- deduplicate same-day events before saving them
- if the same fluid, medication, or intake event may have been reported twice, clarify before recording a second occurrence
- require exact quantities for fluids, medications, and intake whenever those quantities are clinically important
- accumulate same-day water intake and food intake across time blocks instead of treating later amounts as duplicates
- treat medication execution differently from intake totals:
  - if a medication is reported again, first check whether that time point is actually scheduled
  - if it is not scheduled, clarify whether this was a duplicate report, a mistaken report, or an extra dose
- when the day is sufficiently complete, produce a brief clinician-style summary that covers:
- a medication-execution table for today
  - include the full active medication scope from Rita's current medication plan / medication library, not only items already given today
  - show started, pending-start, and paused items when they belong to the current planned scope
  - make clear whether each item was executed today, not due yet today, pending start, or paused
- a daily-status table for today covering non-medication items such as activity, water intake, food intake, vomiting, stool, urine, fluids, blood pressure, and other relevant observations
  - a brief clinician-style summary
    - overall condition today
    - reassuring points today
    - points needing attention
    - what to watch or improve tomorrow
- if a user-provided scoring sheet is available, show that score at the end of the summary
- title the three blocks directly with the date, for example:
  - `4月8日用药情况`
  - `4月8日活动状况`
  - `4月8日总结`
- the date in those titles must be dynamic:
  - use the current local date in UTC+8 / Asia-Shanghai time
  - for example, if the local date is 4月9日, write:
    - `4月9日用药情况`
    - `4月9日活动状况`
    - `4月9日总结`
- do not label sections as “第一部分 / 第二部分 / 第三部分” in user-facing output
- maintain a reminder list for upcoming rechecks or scheduled events
- only save reminder events when the user explicitly provides them
- surface a reminder in the daily summary only on the day before the event
- for a recheck/lab event, that day-before reminder should include:
  - what should be checked
  - which markers need重点关注
  - what questions to ask the doctor, summarized from issues that appeared in the daily records since the last relevant check
- on the evening of the event date, if the user has not yet provided the result, ask for:
  - the recheck / lab result
  - whether there is any new schedule, change, increase, decrease, or follow-up plan
- once the event date has passed and no new reminder is provided, do not keep surfacing old reminders

Focus especially on:

- appetite and actual intake
- vomiting
- stool
- urine amount
- hydration / dehydration
- energy / behavior
- fluids actually given
- medications actually taken
- blood pressure
- new labs or urinalysis

### 2. Treatment suggestion mode

Use this flow when the user asks what to do next medically.

1. Use Rita's existing chart context first.
2. State what data are missing if those data materially affect safety.
3. Separate:
   - what is already being done
   - what is being proposed
   - what should wait for more data
4. Do not write a proposed change into the confirmed plan log until the user explicitly agrees.

### 3. Standalone question mode

Use this flow when the user asks a focused question such as whether a drug is appropriate, whether a value is dangerous, or whether a test is needed.

1. Answer using Rita's chart context plus external evidence when needed.
2. Do not save the discussion by default.
3. Save it only if:
   - the user explicitly asks to save it
   - or it is likely to help future longitudinal decision-making and the user agrees

## Persistence Rules

Apply these rules consistently:

1. Daily updates
   - Save automatically.
   - Maintain date-based chronology.
   - Record both the user-provided facts and the assistant's dated assessment.

2. Proposed treatment suggestions
   - Keep them labeled as proposed until user approval.

3. Confirmed plan changes
   - Save only after user approval.
   - Record:
     - date
     - change type
     - previous plan
     - new plan
     - reason
     - execution status

4. Standalone discussions
   - Do not save automatically.

## File Handling

Assume the Rita workspace is already organized into these areas:

- `01_规则流程`
- `02_日更病程`
- `03_方案与用药`
- `04_参考资料`
- `05_原始病历材料`

Read [references/workspace-map.md](references/workspace-map.md) when you need the exact file roles.

## Clinical Guardrails

Keep the following management assumptions unless newer chart data override them:

- Rita is managed as a canine nephrology case with `CKD 3期` as the current treatment reference frame.
- Re-stage only when newer trends justify it.
- Distinguish clearly between evidence-backed points and inference.
- Do not overstate certainty when blood pressure, electrolytes, acid-base data, or actual medication execution are missing.

## Response Shape

For routine follow-up, prefer this order:

1. Missing key data
2. Comparison with prior data
3. Today's assessment
4. Medication / feeding / testing suggestion
5. Red flags to watch today

Read [references/recording-rules.md](references/recording-rules.md) when you need the save/update rules in more detail.

## External Evidence

When current or high-stakes clinical guidance is needed, prefer current authoritative veterinary sources such as:

- IRIS
- Merck Veterinary Manual
- major veterinary hospital or university references
- peer-reviewed veterinary papers

When using outside evidence:

- say what is directly supported by source material
- say what is your clinical inference
- keep source-based advice aligned with Rita's actual chart context
