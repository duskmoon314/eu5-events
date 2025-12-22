## flavor_ned.19 宗教改革的影响

**时间范围**：1520.1.1 - 1650.1.1（每月 1% 概率触发）

**触发条件**：
- 事件仅对尼德兰（NED）国家触发一次。
- 世界上至少有10个已知国家信仰以下任一宗教：
  - 路德宗
  - 圣公宗
  - 胡斯派
  - 加尔文宗

**关键效果**：
- **选项 A (flavor_ned.19.a)**：
  - 社会价值观变化：`spiritualist_vs_humanist` 向“右”移动。
  - 获得少量威望加成。

- **选项 B (flavor_ned.19.b)**：
  - 社会价值观变化：`traditionalist_vs_innovative` 向“右”移动。
  - 获得少量研究进度加成。

- **选项 C (flavor_ned.19.c)**：
  - 增加神职人员阶层少量满意度。
  - 获得少量政府点数加成。

**背景介绍**：
16世纪至17世纪，宗教改革运动席卷欧洲，新教各派（如路德宗、加尔文宗等）在许多国家兴起，对传统天主教世界秩序构成了挑战。尼德兰地区正处于西班牙哈布斯堡王朝统治之下，宗教矛盾与社会变革交织。此事件模拟了尼德兰当局在面对这场席卷欧洲的宗教思想巨变时，可能采取的不同应对策略及其对国家发展方向的影响。

**完整事件代码**：
```pdx
flavor_ned.19 = {
	type = country_event

	title = flavor_ned.19.title
	desc = flavor_ned.19.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = NED
		from = 1520.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	trigger = {
		any_known_country = {
			count >= 10
			OR = {
				religion = religion:lutheran
				religion = religion:anglican
				religion = religion:hussite #Although technically not part of the reformation, I think it is fair to include them
				religion = religion:calvinist
			}
		}
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ned.19.a

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_right
		}

		add_prestige = prestige_mild_bonus
	}

	option = {
		name = flavor_ned.19.b

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}

		add_research_progress = research_progress_mild_bonus
	}

	option = {
		name = flavor_ned.19.c

		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}

		add_government_power = government_power_mild_bonus
	}
}
```