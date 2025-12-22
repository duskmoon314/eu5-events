## flavor_cas.2304 起义的余波

**时间范围**：1467.1.1 - 1480.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有变量 `cas_revolt_aftermath`。
- 国家拥有变量 `cas_had_first_irmandino_revolt`。
- 国内**没有**任何名为“伟大的伊尔曼迪诺起义”的叛军。
- 完全拥有整个“加利西亚地区”。

**关键效果**：
- **选项 A (历史选项)**：
  - 获得少量威望加成。
  - 在完全拥有的加利西亚地区内：
    - 所有地点获得大量控制度加成。
    - 所有人口获得巨量满意度惩罚。
  - 社会价值观“集权化 vs 去中心化”向左移动（趋向集权化）。

- **选项 B**：
  - 获得少量威望加成。
  - 在完全拥有的加利西亚地区内：
    - 所有地点获得大量控制度惩罚。
    - 所有人口获得巨量满意度加成。
  - 社会价值观“集权化 vs 去中心化”向右移动（趋向去中心化）。

**事件后**：移除变量 `cas_revolt_aftermath` 和 `cas_had_first_irmandino_revolt`。

**背景介绍**：
该事件模拟了卡斯蒂利亚王国在成功镇压了第一次伊尔曼迪诺起义后，对加利西亚地区进行治理的十字路口。伊尔曼迪诺起义是一场由农民和下层贵族发起的、反对封建领主压迫和中央集权的大规模叛乱。在叛乱被平定后，王室面临着如何巩固统治、安抚或惩戒当地人口的抉择。选项反映了两种截然不同的治理哲学：是加强中央控制、压制地方势力，还是采取怀柔政策、给予地方更多自治以换取稳定。

**完整事件代码**：
```txt
flavor_cas.2304 = { #The Aftermath of the Revolt
	type = country_event
	title = flavor_cas.2304.title
	desc = flavor_cas.2304.desc

	fire_only_once = yes

	historical_info = flavor_cas.2304.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1467.1.1
		to = 1480.1.1
		monthly_chance = 1
	}

	trigger = {
		has_variable = cas_revolt_aftermath
		has_variable = cas_had_first_irmandino_revolt
		NOT = {
			any_rebel = {
				rebel_name_key = great_irmandino_revolt
			}
		}
		own_entire_area = area:galicia_area
	}

	option = {
		name = flavor_cas.2304.a
		historical_option = yes
		add_prestige = prestige_mild_bonus
		custom_tooltip = {
			text = flavor_cas.2304.a.tt
			area:galicia_area = {
				every_location_in_area = {
					limit = { owner ?= root }
					change_control = control_severe_bonus
					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_extreme_penalty
					}
				}
			}
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
	}

	option = {
		name = flavor_cas.2304.b
		add_prestige = prestige_mild_bonus
		custom_tooltip = {
			text = flavor_cas.2304.b.tt
			area:galicia_area = {
				every_location_in_area = {
					limit = { owner ?= root }
					change_control = control_severe_penalty
					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_extreme_bonus
					}
				}
			}
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }
	}

	after = {
		remove_variable = cas_revolt_aftermath
		remove_variable = cas_had_first_irmandino_revolt
	}
}
```