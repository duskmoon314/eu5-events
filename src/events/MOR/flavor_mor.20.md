## [flavor_mor.20] 贵族家族成员入阁

**时间范围**  
无明确 `from` 和 `to` 日期，事件在满足触发条件后以动态方式发生。

**触发条件**  
- 国家已采用政府改革：`powerful_vizierships_reform`（强大的维齐尔制度）
- 内阁中存在至少一名符合以下条件的成员：
  - 属于 `nobles_estate`（贵族阶层）
  - 拥有家族（`has_dynasty = yes`）

**关键效果**  
- **选项 A（`flavor_mor.20.a`）**：
  - 创建一个新角色，其家族与内阁中符合条件的贵族成员相同，并归属于贵族阶层
  - 增加政府权力惩罚（`government_power_extreme_penalty`）

- **选项 B（`flavor_mor.20.b`）**：
  - 增加少量政府权力奖励（`government_power_weak_bonus`）
  - 降低少量稳定度（`stability_mild_penalty`）
  - 大幅降低贵族阶层满意度（`estate_satisfaction_extreme_penalty`）
  - 隐藏效果：降低废除维齐尔制度的难度（减少变量 `viziership_variable` 0.05）

**背景介绍**  
在采用强大维齐尔制度的国家中，贵族家族常借机安排成员进入内阁以扩大影响力。当内阁中出现拥有显赫家族的贵族成员时，统治者面临抉择：是接纳其家族的另一成员以巩固贵族支持，还是拒绝这一安排以维护中央权威，但可能引发贵族不满并削弱维齐尔制度的稳定性。

**完整事件代码**
```plaintext
flavor_mor.20 = {
	type = country_event
	title = flavor_mor.20.title
	desc = flavor_mor.20.desc

	trigger = {
		has_reform = government_reform:powerful_vizierships_reform
		any_cabinet_character = {
			has_estate = estate_type:nobles_estate
			has_dynasty = yes
		}
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_cabinet_character = {
			limit = {
				NOT = { has_variable = cabinet_dynasty_variable }
				has_estate = estate_type:nobles_estate
				has_dynasty = yes
			}
			save_scope_as = target_character
			set_variable = {
				name = cabinet_dynasty_variable
				years = 2
			}
		}
		ruler_or_regent ?= { save_scope_as = target_character2 }
	}

	option = {
		name = flavor_mor.20.a

		create_character = {
			dynasty = scope:target_character.dynasty
			estate = estate_type:nobles_estate
		}
		add_government_power = government_power_extreme_penalty
	}

	option = {
		name = flavor_mor.20.b

		add_government_power = government_power_weak_bonus
		add_stability = stability_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_extreme_penalty
		}

		custom_tooltip = {
			text = easier_to_repeal_viziership_tt
			change_variable = {
				name = viziership_variable
				subtract = 0.05
			}
		}
	}
}
```