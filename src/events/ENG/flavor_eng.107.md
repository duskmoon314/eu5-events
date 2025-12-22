## flavor_eng.107 都铎王朝的仁慈税

**时间范围**：1490.1.1 - 1600.1.1（每月 5% 概率）

**触发条件**：
- 国家为 `ENG`（英格兰）或 `GBR`（大不列颠）。
- 国家拥有统治者。
- 满足以下任一条件：
  - 统治者是人物 `eng_henry_tudor`（亨利·都铎）。
  - 统治者的外交能力 `dip` 和管理能力 `adm` 均不低于 25，并且属于 `york_dynasty`（约克王朝）或 `lancaster_dynasty`（兰开斯特王朝）。
- 国家未拥有变量 `supports_house_of_york` 或 `supports_house_of_lancaster`。
- 国家未处于战争状态。
- 国家稳定度大于 75%。
- 国家政府力量大于 90。

**关键效果**：
- **选项 A (历史选项)**：
  - 触发条件：统治者是 `eng_henry_tudor`。
  - 效果：
    - 设置变量 `benevolence_tax` 值为 1。
    - 为 `nobles_estate`（贵族阶层）、`burghers_estate`（市民阶层）、`clergy_estate`（教士阶层）和 `peasants_estate`（农民阶层）均增加 `estate_satisfaction_severe_bonus`（阶层满意度大幅提升）。
- **选项 B**：
  - 触发条件：统治者不是 `eng_henry_tudor`。
  - 效果：
    - 设置变量 `benevolence_tax` 值为 1。
- **选项 C**：
  - 触发条件：统治者不是 `eng_henry_tudor`。
  - 效果：
    - 为 `nobles_estate`（贵族阶层）、`burghers_estate`（市民阶层）、`clergy_estate`（教士阶层）和 `peasants_estate`（农民阶层）均增加 `estate_satisfaction_severe_bonus`（阶层满意度大幅提升）。

**背景介绍**：
该事件模拟了英格兰在都铎王朝时期，特别是亨利七世（亨利·都铎）为巩固统治、结束玫瑰战争后的动荡，可能采取的一项财政与安抚政策——“仁慈税”。在稳定且强大的政府领导下，统治者有机会通过税收或恩惠来调和国内主要社会阶层的关系，以换取他们的支持与忠诚，从而加强王权和国家内部凝聚力。

**完整事件代码**：
```pdx
flavor_eng.107 = {
	type = country_event
	title = flavor_eng.107.title
	desc = flavor_eng.107.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1490.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {
		has_ruler = yes
		OR = {
			AND = {
				exists = character:eng_henry_tudor
				ruler ?= character:eng_henry_tudor
			}
			AND = {
				ruler ?= {
					dip >= 25
					adm >= 25
					OR = {
						AND = {
							exists = dynasty:york_dynasty
							dynasty = dynasty:york_dynasty
						}
						AND = {
							exists = dynasty:lancaster_dynasty
							dynasty = dynasty:lancaster_dynasty
						}
					}
				}
			}
		}

		NOT = {
			OR = {
				has_variable = supports_house_of_york
				has_variable = supports_house_of_lancaster
			}
		}

		at_war = no

		stability > 75
		government_power > 90

	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = { save_scope_as = target_location }

	}

	option = {
		historical_option = yes
		name = flavor_eng.107.a
		trigger = { ruler = character:eng_henry_tudor }

		custom_tooltip = {
			text = flavor_eng.107.a.custom
			set_variable = { name = benevolence_tax value = 1 }
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_bonus }

	}

	option = {
		name = flavor_eng.107.b
		trigger = { NOT = { ruler = character:eng_henry_tudor } }

		custom_tooltip = {
			text = flavor_eng.107.a.custom
			set_variable = { name = benevolence_tax value = 1 }
		}

	}

	option = {
		name = flavor_eng.107.c
		trigger = { NOT = { ruler = character:eng_henry_tudor } }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_bonus }

	}

	historical_info = flavor_eng.107.historical_info

}
```