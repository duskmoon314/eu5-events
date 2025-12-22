## flavor_eng.4 约克王朝传统

**时间范围**：1490.1.1 - 1600.1.1（每月 5% 概率触发）

**触发条件**：
- 国家为 `ENG`（英格兰）或 `GBR`（大不列颠）。
- 王朝 `york_dynasty`（约克王朝）存在。
- 当前统治者的王朝为 `york_dynasty`（约克王朝）。
- 国家至少拥有以下政策之一：
  - `administrative_clergy_policy`（行政神职人员政策）
  - `nobles_of_the_robe_policy`（穿袍贵族政策）
  - `dynastic_administration_policy`（王朝行政政策）

**关键效果**：
- **选项 A (历史选项)**：
  - 启用 `yorkist_tradition_policy`（约克传统政策）。
  - 设置变量 `yorkist_tradition` 为 1。
  - 贵族阶层满意度遭受严重惩罚。
- **选项 B**：
  - 市民阶层满意度遭受严重惩罚。
  - 社会价值观 `aristocracy_vs_plutocracy`（贵族制 vs 财阀制）向左移动（更倾向贵族制）。
  - 如果国家**未**拥有 `administrative_clergy_policy`（行政神职人员政策），则：
    - 神职人员阶层满意度遭受严重惩罚。

**背景介绍**：
该事件模拟了约克王朝统治英格兰时期，关于王朝治理传统与新兴社会力量之间平衡的抉择。在玫瑰战争后，约克家族巩固了王权，但其统治方式面临着传统贵族、新兴市民阶层以及教会力量的不同诉求。事件反映了君主需要在强化王朝权威与平衡各阶层利益之间做出选择，这一决策将影响国家的行政结构和社会稳定。

**完整事件代码**：
```pdx
flavor_eng.4 = {
	hide_portraits = yes
	type = country_event
	fire_only_once = yes
	title = flavor_eng.4.title
	desc = flavor_eng.4.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1490.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {

		exists = dynasty:york_dynasty
		ruler.dynasty ?= dynasty:york_dynasty

		OR = {
			has_policy = administrative_clergy_policy
			has_policy = nobles_of_the_robe_policy
			has_policy = dynastic_administration_policy
		}

	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = {
			save_scope_as = target_location
		}

		ruler ?= {
			save_scope_as = target_character
		}

	}

	option = {
		name = flavor_eng.4.a
		historical_option = yes

		custom_tooltip = {
			text = enable_yorkist_tradition_policy
			set_variable = { name = yorkist_tradition value = 1 }
		}

		add_policy = policy:yorkist_tradition_policy

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}

	}

	option = {
		name = flavor_eng.4.b

		add_estate_satisfaction = { type = estate_type:burghers_estate
			value = estate_satisfaction_severe_penalty
		}

		change_societal_value = {
			type = aristocracy_vs_plutocracy
			value = societal_value_move_to_left
		}

		if = {
			limit = {
				NOT = {
					has_policy = administrative_clergy_policy
				}
			}
			add_estate_satisfaction = { type = estate_type:clergy_estate
				value = estate_satisfaction_severe_penalty
			}
			custom_tooltip = flavor_eng.4.tt1
		}

	}

	historical_info = flavor_eng.4.historical_info

}
```