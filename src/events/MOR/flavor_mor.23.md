## [flavor_mor.23] 贵族不满与维齐尔权力

**时间范围**  
无明确起止日期（动态事件），触发后每月概率未知（代码未指定 `monthly_chance`）

**触发条件**  
- 国家已实施政府改革：`powerful_vizierships_reform`（强大的维齐尔制度）
- 贵族阶层满意度低于 0.25（`estate_satisfaction:nobles_estate < 0.25`）
- 内阁中至少有一位成员属于贵族阶层（`any_cabinet_character = { has_estate = estate_type:nobles_estate }`）

**关键效果**  
- **选项 A**（`flavor_mor.23.a`）：  
  随机触发以下两种效果之一（各 50% 概率）：
  1. 处决统治者或摄政（`kill_character`，原因：`execution`）
  2. 获得大量政府权力（`add_government_power = government_power_extreme_bonus`），并降低维齐尔制度相关变量值（`viziership_variable` 减少 0.1）

**背景介绍**  
在实行强大维齐尔制度的国家中，贵族阶层若长期对统治不满，可能利用其在内阁中的影响力发起政治对抗。此事件反映了贵族与中央权力之间的紧张关系，可能导致统治者被推翻或政府通过妥协暂时稳定局势。

**完整事件代码**  
```plaintext
flavor_mor.23 = {
	type = country_event
	title = flavor_mor.23.title
	desc = flavor_mor.23.desc

	trigger = {
		has_reform = government_reform:powerful_vizierships_reform
		estate_satisfaction:nobles_estate < 0.25
		any_cabinet_character = {
			has_estate = estate_type:nobles_estate
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= { save_scope_as = target_character }
		save_scope_as = target_country
		random_cabinet_character = {
			limit = { has_estate = estate_type:nobles_estate }
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_mor.23.a

		random_list = {
			1 = {
				kill_character = {
					target = scope:target_character
					reason = execution
				}
			}

			1 = {
				add_government_power = government_power_extreme_bonus
				custom_tooltip = {
					text = easier_to_repeal_viziership_tt
					change_variable = {
						name = viziership_variable
						subtract = 0.1
					}
				}
			}
		}
	}
}
```