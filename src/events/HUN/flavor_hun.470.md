## [flavor_hun.470] 斯拉夫人特权

**时间范围**：1381.1.1 - 1391.1.1，每月 5% 概率触发

**触发条件**：
- 玩家控制的国家（`root`）必须拥有斯洛伐克地区（`area:slovakia_area`）内的至少一个地点。
- 在该地区内，必须同时满足以下两个条件：
    1. 存在一个地点，其本地文化统一度（`local_cultural_unity`）小于 1，并且该地点内存在斯洛伐克文化（`culture:slovak`）的人口。
    2. 存在一个地点，其本地文化统一度（`local_cultural_influence`）小于 1，并且该地点内存在喀尔巴阡德意志文化（`culture:german_carpathian`）的人口。

**关键效果**：
- **选项 A (历史选项)**：
    - 对喀尔巴阡德意志文化施加严重惩罚级别的文化影响力（`add_cultural_influence = cultural_influence_severe_penalty`）。
    - 在斯洛伐克地区内，所有由玩家或其附属国拥有的地点中，属于玩家且为斯洛伐克文化的人口获得轻度满意加成（`add_pop_satisfaction = pop_satisfaction_mild_bonus`）。
- **选项 B**：
    - 对斯洛伐克文化施加严重惩罚级别的文化影响力（`add_cultural_influence = cultural_influence_severe_penalty`）。
    - 在斯洛伐克地区内，所有由玩家或其附属国拥有的地点中，属于玩家且为喀尔巴阡德意志文化的人口获得轻度满意加成（`add_pop_satisfaction = pop_satisfaction_mild_bonus`）。
- **选项 C**：
    - 国家威望受到轻度惩罚（`add_prestige = prestige_mild_penalty`）。

**背景介绍**：
“斯拉夫人特权”事件反映了14世纪末匈牙利王国统治下斯洛伐克地区的族群关系。该地区居住着斯洛伐克人和喀尔巴阡德意志人（主要是矿工和市民），文化上并不统一。匈牙利王室面临如何平衡这两个族群权益、维持地区稳定的治理抉择。选择支持一方可能会提升该族群的满意度，但会以牺牲另一方的影响力为代价，而回避决策则可能损害国家威望。

**完整事件代码**：
```pdx
flavor_hun.470 = { #Privilegium Pro Slavis
	type = country_event
	title = flavor_hun.470.title
	desc = flavor_hun.470.desc

	fire_only_once = yes

	historical_info = flavor_hun.470.historical_info

	dynamic_historical_event = {
		tag = HUN
		from = 1381.1.1
		to = 1391.1.1
		monthly_chance = 5
	}

	trigger = {
		area:slovakia_area = {
			any_location_in_area = {
				owner = root
				local_cultural_unity < 1
				any_pop = {
					culture = culture:slovak
				}
			}
		}
		area:slovakia_area = {
			any_location_in_area = {
				owner = root
				local_cultural_unity < 1
				any_pop = {
					culture = culture:german_carpathian
				}
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_hun.470.a
		historical_option = yes
		culture:german_carpathian = { add_cultural_influence = cultural_influence_severe_penalty }
		custom_tooltip = {
			text = support_slovak_side
			area:slovakia_area = {
				every_location_in_area = {
					limit = {
						OR = {
							owner = root
							owner = { is_subject_of = root }
						}
					}
					every_pop = {
						limit = {
							owner = root
							culture = culture:slovak
						}
						add_pop_satisfaction = pop_satisfaction_mild_bonus
					}
				}
			}
		}
	}

	option = {
		name = flavor_hun.470.b
		culture:slovak = { add_cultural_influence = cultural_influence_severe_penalty }
		custom_tooltip = {
			text = support_german_carpathian_side
			area:slovakia_area = {
				every_location_in_area = {
					limit = {
						OR = {
							owner = root
							owner = { is_subject_of = root }
						}
					}
					every_pop = {
						limit = {
							owner = root
							culture = culture:german_carpathian
						}
						add_pop_satisfaction = pop_satisfaction_mild_bonus
					}
				}
			}
		}
	}

	option = {
		name = flavor_hun.470.c
		add_prestige = prestige_mild_penalty
	}
}
```