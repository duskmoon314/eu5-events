## flavor_rus.1 诺夫哥罗德贵族处置

**时间范围**：1450.1.1 - 1551.1.1（每月 5% 概率触发）

**触发条件**：
- 国家 `MOS`（莫斯科）不存在。
- 国家 `NOV`（诺夫哥罗德）不存在。
- 省份 `novgorod` 满足以下条件：
  - 拥有至少 1 个贵族阶层人口。
  - 其所有者为触发事件的国家。
  - 其控制者为触发事件的国家。

**关键效果**：
- **选项 A (历史选项)**：
  - 在省份 `novgorod` 添加持续 60 个月的 `add_unrest_5_modifier` 修正（可叠加与延长）。
  - 所有属于触发国且为贵族阶层的人口，其满意度降低 `pop_satisfaction_ultimate_penalty`。
  - 社会价值观变化：
    - `aristocracy_vs_plutocracy` 向左移动（加强贵族/削弱财阀）。
    - `serfdom_vs_free_subjects` 向左移动（加强农奴制/削弱自由民）。
    - `capital_economy_vs_traditional_economy` 向右移动（加强资本经济/削弱传统经济）。
  - 增加 `government_power_mild_bonus` 的政府权力。

- **选项 B**：
  - 触发国文化获得 `cultural_influence_mild_penalty` 的文化影响力惩罚。
  - 社会价值观变化：
    - `capital_economy_vs_traditional_economy` 向左移动（加强传统经济/削弱资本经济）。
    - `aristocracy_vs_plutocracy` 向右移动（加强财阀/削弱贵族）。

- **选项 C**：
  - **触发前提**：当前统治者拥有 `malevolent`（恶毒）特质。
  - 在省份 `novgorod` 中，所有属于触发国、为贵族阶层且文化与触发国主流文化不同的人口，其人口规模减少 50%。
  - 省份 `novgorod` 的控制度增加 `control_ultimate_bonus`。
  - 社会价值观 `aristocracy_vs_plutocracy` 向左移动（加强贵族/削弱财阀）。

**背景介绍**：
该事件模拟了俄罗斯（RUS）在1450年至1551年间，在吞并或控制原诺夫哥罗德地区后，如何处置当地具有影响力的贵族阶层。不同的选项代表了中央政权可能采取的不同策略：严厉镇压、妥协安抚或针对性的文化清洗，这些选择将深刻影响该地区的稳定、社会结构以及国家整体的发展方向。

**完整事件代码**：
```pdx
flavor_rus.1 = {
	type = country_event
	title = flavor_rus.1.title
	desc = flavor_rus.1.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1450.1.1
		to = 1551.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}
	
	trigger = {

		NOT = { country_exists = c:MOS }

		NOT = { country_exists = c:NOV }

		location:novgorod = {
			num_pop_type:nobles > 0
			owner = root
			controller = root
		}

	}

	immediate = {

		location:novgorod = {
			save_scope_as = target_location
		}

		religion = {
			save_scope_as = target_religion
		}
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }

	}


	option = {
		name = flavor_rus.1.a
		historical_option = yes

		location:novgorod = {
			add_location_modifier = {
				modifier = add_unrest_5_modifier
				months = 60
				mode = add_and_extend
			}
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:nobles
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_penalty
			}
		}

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_left }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_left }

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_right }

		add_government_power = government_power_mild_bonus

	}
	option = {
		name = flavor_rus.1.b

		culture = {
			add_cultural_influence = cultural_influence_mild_penalty
		}

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_left }
		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_right }

	}

	option = {
		name = flavor_rus.1.c
		trigger = {
			ruler = {
				has_trait = malevolent
			}
		}

		location:novgorod = {
			every_pop = {
				limit = {
					owner = root
					pop_type = pop_type:nobles
					NOT = { culture = root.culture }
				}
				add_pop_size = {
					value = pop_size
					multiply = -0.5
				}
			}
			change_control = control_ultimate_bonus
		}

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_move_to_left }

	}

	historical_info = flavor_rus.1.historical_info

}
```