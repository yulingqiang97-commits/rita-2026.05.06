# Template Variables

Use this sheet when adapting the template for another dog.

## Required replacements

| Placeholder | Example | Meaning |
|---|---|---|
| `{{case_name}}` | `Momo` | Dog name |
| `{{dog_weight_kg}}` | `18 kg` | Current working weight |
| `{{default_reference_frame}}` | `CKD 2期` | Default renal staging reference frame |
| `{{workspace_root}}` | `D:\Cases\Momo` | Case root folder |
| `{{daily_log_filename}}` | `Momo_日更记录.md` | Main daily log |
| `{{plan_change_filename}}` | `Momo_方案变更记录.md` | Confirmed plan log |
| `{{current_medication_filename}}` | `Momo_当前用药正式表.md` | Current medication table |

## Optional replacements

| Item | Example |
|---|---|
| blood pressure target note | `收缩压目标 110-140 mmHg` |
| special risks | `蛋白尿、高磷、酸中毒、胰腺炎史` |
| preferred summary style | `表格 + 简短医生式总结` |

## Activation steps

1. Copy the folder to the intended skill location.
2. Replace the placeholders.
3. Rename `TEMPLATE_SKILL.md` to `SKILL.md`.
4. Keep the reference files or merge them if you want a smaller skill.

If you want it to remain non-triggering, keep the current filename and location unchanged.
