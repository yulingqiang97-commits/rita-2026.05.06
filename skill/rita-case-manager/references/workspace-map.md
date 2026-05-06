# Workspace Map

Use this reference when you need to know where Rita case information belongs.

## Root behavior

- Keep the active memory file at workspace root as `CLAUDE.md`.
- Treat the workspace as the source of truth for Rita's longitudinal chart.
- Keep the primary handoff entry at workspace root as `00_打开这里_交接文档.md`.
- Keep the Codex project instruction entry at workspace root as `AGENTS.md`.

## Folder roles

### `01_规则流程`

Use for:

- workflow definitions
- process notes
- operational rules

### `02_日更病程`

Use for:

- daily status log
- dated clinical progression
- case-data updates
- monitoring sheets
- saved discussion notes only if they were approved for storage

Key files currently expected here:

- `Rita_日更记录.md`
- `Rita_病程追踪_YYYY-MM-DD.md`
- `Rita_病例数据更新_YYYY-MM-DD.md`
- `Rita_每日监测记录表.md`
- `Rita_讨论归档.md`

### `03_方案与用药`

Use for:

- confirmed plan changes
- current medication plans
- current abnormal-marker tables
- feeding and medication tables
- disease-management summaries

Key files currently expected here:

- `Rita_方案变更记录.md`
- `Rita_当前用药方案_YYYY-MM-DD.md`
- `Rita_当前异常指标表_YYYY-MM-DD.md`
- `Rita_早晚喂饭喂药总表_YYYY-MM-DD.md`
- `Rita_肾脏处方粮喂食方案_YYYY-MM-DD.md`

### `04_参考资料`

Use for:

- downloaded veterinary references
- literature index files

### `05_原始病历材料`

Use for:

- original lab images
- PDFs
- raw source materials

### `06_额外病例跟进`

Use for:

- non-Rita cases that still need longitudinal follow-up
- separate case summaries
- separate follow-up logs
- raw materials for extra tracked cases

## Save discipline

- Daily updates go to the daily-log area by default.
- Confirmed plan changes go to the plan-change file only after user approval.
- Standalone discussions stay unsaved unless the user asks to save them or explicitly agrees.
