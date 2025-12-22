## flavor_mam.56 行政改革

**时间范围**：1380.1.1 - 1450.1.1（每月 1% 概率触发）

**触发条件**：
- 国家为马穆鲁克（MAM）。
- 国家主流文化不是贝都因文化（bedouin_culture）。
- 国家总人口中，贝都因文化人口占比大于 0%。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加少量稳定度。
  - 社会价值观向“中央集权 vs 地方分权”的左侧（中央集权方向）移动。
  - 所有由本国控制的、文化为贝都因的人口，其满意度将受到严重惩罚。
- **选项 B**：
  - 减少少量稳定度。
  - 社会价值观向“中央集权 vs 地方分权”的右侧（地方分权方向）移动。

**背景介绍**：
在14世纪末至15世纪中叶，马穆鲁克苏丹国面临着如何整合其境内广大的贝都因部落的治理挑战。这些游牧民族有着独特的文化和松散的社会结构，与中央政府的集权化管理模式存在天然张力。此事件反映了马穆鲁克统治者试图推行行政改革，以加强对这些边缘地区的控制，但改革不可避免地会触及地方传统势力，引发不满。

**完整事件代码**：
```txt
flavor_mam.56 = { #Administrative Reform
	type = country_event
	title = flavor_mam.56.title
	desc = flavor_mam.56.desc

	fire_only_once = yes

	historical_info = flavor_mam.56.historical_info

	dynamic_historical_event = {
		tag = MAM
		from = 1380.1.1
		to = 1450.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	trigger = {
		"culture_percentage_in_country(culture:bedouin_culture)" > 0
		culture != culture:bedouin_culture
	}

	immediate = {
		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mam.56.a
		historical_option = yes
		add_stability = stability_mild_bonus
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		custom_tooltip = {
			text = flavor_mam.56.a.tt
			every_province = {
				every_location_in_province = {
					every_pop = {
						limit = {
							owner = root
							culture = culture:bedouin_culture
						}
						add_pop_satisfaction = pop_satisfaction_severe_penalty
					}
				}
			}
		}
	}

	option = {
		name = flavor_mam.56.b
		add_stability = stability_mild_penalty
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
	}
}
```