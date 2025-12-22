## flavor_hun.530 斯洛伐克民族觉醒

**时间范围**：1750.1.1 - 1810.1.1，每月 10% 概率触发

**触发条件**：
- 国家为匈牙利（`tag = HUN`）。
- 斯洛伐克地区（`area:slovakia_area`）内，至少有一个省份满足以下所有条件：
  - 该省份由玩家（`root`）控制。
  - 该省份的本地文化统一度（`local_cultural_unity`）小于 1。
  - 该省份存在至少一个斯洛伐克文化（`culture:slovak`）的人口（`pop`）。

**关键效果**：
- **选项 A**：
  - 名称：`flavor_hun.530.a`
  - 效果：
    - 增加极端惩罚级别的稳定度（`add_stability = stability_extreme_penalty`）。
    - 将社会价值观“中央集权 vs 地方分权”向“右”（即地方分权）方向移动（`change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }`）。
    - 自定义提示文本 `hungary_accepted_slovak_autonomy`，其实际效果为：在所有玩家拥有的、且存在斯洛伐克文化人口的省份中，为每一个属于玩家且为斯洛伐克文化的人口增加极端奖励级别的人口满意度（`add_pop_satisfaction = pop_satisfaction_extreme_bonus`）。

- **选项 B**：
  - 名称：`flavor_hun.530.b`
  - **历史选项**（`historical_option = yes`）
  - 效果：
    - 增加极端奖励级别的稳定度（`add_stability = stability_extreme_bonus`）。
    - 将社会价值观“中央集权 vs 中央集权”向“左”（即中央集权）方向移动（`change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }`）。
    - 自定义提示文本 `hungary_rejected_slovak_autonomy`，其实际效果为：在所有玩家拥有的、且存在斯洛伐克文化人口的省份中，为每一个属于玩家且为斯洛伐克文化的人口增加终极惩罚级别的人口满意度（`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`）。

**背景介绍**：
18世纪中后期至19世纪初，在启蒙运动和浪漫主义思潮的影响下，中欧的斯洛伐克地区兴起了民族觉醒运动。斯洛伐克知识分子开始致力于复兴斯洛伐克语言、文化和民族认同，以区别于占主导地位的匈牙利文化。这一运动对当时统治该地区的匈牙利王国构成了挑战，匈牙利当局面临着是承认并容纳斯洛伐克人的民族诉求以维持稳定，还是加强中央集权、压制民族主义倾向以巩固统治的两难抉择。

**完整事件代码**：
```pdxscript
flavor_hun.530 = { #Slovak National Awakening
	type = country_event
	fire_only_once = yes
	title = flavor_hun.530.title
	desc = flavor_hun.530.desc

	historical_info = flavor_hun.530.historical_info

	dynamic_historical_event = {
		tag = HUN
		from = 1750.1.1
		to = 1810.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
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
	}

	option = {
		name = flavor_hun.530.a
		add_stability = stability_extreme_penalty
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }
		custom_tooltip = {
			text = hungary_accepted_slovak_autonomy
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						culture = culture:slovak
					}
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:slovak
					}
					add_pop_satisfaction = pop_satisfaction_extreme_bonus
				}
			}
		}
	}

	option = {
		name = flavor_hun.530.b
		historical_option = yes
		add_stability = stability_extreme_bonus
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		custom_tooltip = {
			text = hungary_rejected_slovak_autonomy
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						culture = culture:slovak
					}
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:slovak
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}
	}
}
```