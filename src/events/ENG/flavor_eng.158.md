## flavor_eng.158 都铎王朝的挑战

**时间范围**：1590.1.1 - 1700.1.1 （每月 5% 概率）

**触发条件**：
- 国家为 `ENG`（英格兰）或 `GBR`（大不列颠）。
- 拥有议会制政体 (`modifier:has_a_parliamentary_system = yes`)。
- 统治者属于都铎王朝 (`dynasty = dynasty:tudor_dynasty`)。
- 满足以下至少一个条件：
  - 没有继承人 **且** 统治者年龄超过40岁。
  - 政府力量 (`government_power`) 小于等于75。
  - 稳定度 (`stability`) 小于等于50。
  - 国教 (`dominant_religion`) 与本国宗教 (`root.religion`) 不同。

**关键效果**：
- **选项 A (历史选项)**：
  - 统治者获得特质 `trait:inspiring_leader`。
  - 增加少量政府力量 (`government_power_weak_bonus`)。
  - 增加少量威望 (`prestige_weak_bonus`)。
  - 增加贵族、农民、市民阶层满意度各少量 (`estate_satisfaction_weak_bonus`)。
  - 显示自定义提示 `flavor_eng.158.tt1`。
- **选项 B**：
  - 增加大量政府力量 (`government_power_severe_bonus`)。
  - 增加大量威望 (`prestige_severe_bonus`)。
- **选项 C**：
  - 增加贵族、农民、市民、神职人员阶层满意度各大量 (`estate_satisfaction_severe_bonus`)。

**背景介绍**：
在都铎王朝统治末期，尤其是在伊丽莎白一世之后，英格兰面临着王位继承危机、宗教冲突以及议会与王权之间的紧张关系。此事件模拟了都铎君主在王朝统治不稳、国内矛盾加剧的背景下，为巩固权威、争取各阶层支持而可能采取的不同策略。

**完整事件代码**：
```pdx
flavor_eng.158 = {
	type = country_event
	title = flavor_eng.158.title
	desc = flavor_eng.158.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1590.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {

		modifier:has_a_parliamentary_system = yes

		ruler ?= {
			dynasty = dynasty:tudor_dynasty
		}

		OR = {
			AND = {
				has_heir = no
				ruler = {
					age_in_years > 40
				}
			}
			government_power <= 75
			stability <= 50
			NOT = { dominant_religion = root.religion }
		}

	}
	
	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		capital = { save_scope_as = target_location }

		ruler = { save_scope_as = target_character }

	}

	option = {
		name = flavor_eng.158.a
		historical_option = yes

		ruler = { add_trait = trait:inspiring_leader }

		add_government_power = government_power_weak_bonus

		add_prestige = prestige_weak_bonus

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_weak_bonus }

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }

		custom_tooltip = flavor_eng.158.tt1

	}

	option = {
		name = flavor_eng.158.b

		add_government_power = government_power_severe_bonus

		add_prestige = prestige_severe_bonus

	}

	option = {
		name = flavor_eng.158.c

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_bonus }

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_severe_bonus }

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }

	}

}
```