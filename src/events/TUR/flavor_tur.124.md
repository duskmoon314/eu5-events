## flavor_tur.124 安纳托利亚匪患

**时间范围**：1600.1.1 - 1737.1.1（每月 10% 概率）

**触发条件**：
- 拥有至少3个位于安纳托利亚地区（region:anatolia_region）的农村定居点（location_rank:rural_settlement）。
- 满足以下任意一项：
  - 稳定度低于60。
  - 政府力量低于50。
  - 处于内战状态（in_civil_war = yes）。

**关键效果**：
- **选项 A (历史选项)**：
  - 触发条件：已采用“塞克班制度”（sekban_system）政府改革。
  - 效果：
    - 增加相当于12个月基础人力（monthly_manpower）的全国人力。
    - 社会价值观“农奴制 vs 自由民”小幅右移（向自由民方向）。
    - 有60%概率在1至3年内触发后续事件 `flavor_tur.125`。
- **选项 B**：
  - 触发条件：未废除蒂玛尔制度（即不存在变量 `abolished_timariot_system`）。
  - 效果：
    - 移除“基础蒂玛尔制度”（basic_timariot_system）或“扩展蒂玛尔制度”（expanded_timariot_system）改革（若已采用）。
    - 移除变量 `expanded_timariot_system`。
    - 采用“塞克班制度”（sekban_system）政府改革。
    - 设置变量 `tur_sekban_system`。
    - 社会价值观“农奴制 vs 自由民”小幅右移（向自由民方向）。
    - 有60%概率在1至3年内触发后续事件 `flavor_tur.125`。
- **选项 C**：
  - 触发条件：已解锁“巴希巴祖克”（bashi_bazouks）军事科技。
  - 效果：
    - 农民阶层（peasants_estate）满意度严重下降。
    - 获得持续15年的国家修正“受惊吓的农民”（terrified_peasants_modifier）。
    - 社会价值观“农奴制 vs 自由民”小幅左移（向农奴制方向）。
    - 有33%概率在1至3年内触发后续事件 `flavor_tur.125`。
- **选项 D**：
  - 效果：
    - 稳定度小幅增加。
    - 有95%概率在1至3年内触发后续事件 `flavor_tur.125`。

**背景介绍**：
在奥斯曼帝国统治时期，安纳托利亚地区的社会秩序时常受到匪患的挑战。尤其是在中央权威衰落、地方控制力减弱或国家陷入动荡的时期，农村地区的不法活动会显著增加。这些匪徒（通常被称为“塞克班”或“杰拉里”）不仅劫掠乡村，有时也会被政府收编为非常规军事力量，反映了帝国在传统军事封建制度（蒂玛尔）与现代中央集权军队需求之间的挣扎。本事件模拟了帝国政府面对这一治安问题时的不同应对策略及其深远影响。

**完整事件代码**：
```pdx
flavor_tur.124 = { #Anatolian Brigands
	type = country_event
	title = flavor_tur.124.title

	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					NOT = { has_variable = abolished_timariot_system }
				}
				desc = flavor_tur.124.no_sekban.desc
			}
			triggered_desc = {
				trigger = {
					has_reform = government_reform:sekban_system
				}
				desc = flavor_tur.124.has_sekban.desc
			}
		}
	}

	historical_info = flavor_tur.124.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1600.1.1
		to = 1737.1.1
		monthly_chance = 10
	}

	trigger = {

		any_owned_location = {
			region = region:anatolia_region
			location_rank = location_rank:rural_settlement
			count >= 3
		}

 		OR = {
			stability < 60
			government_power < 50
			in_civil_war = yes
		}
	}

	immediate = {

		ordered_owned_location = {
			order_by = { #Get the least controlled ones
                value = local_control
                multiply = -1
            }
			limit = {
				region = region:anatolia_region
				location_rank = location_rank:rural_settlement
			}
			max = 3
			change_prosperity = prosperity_extreme_penalty
		}
	}

	option = {
		name = flavor_tur.124.a
		historical_option = yes

		trigger = { has_reform = government_reform:sekban_system }

		add_manpower = { value = root.monthly_manpower multiply = 12 }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }

		custom_tooltip = {
			text = anatolian_brigands_maybe_more_problems.tt
			random = {
				chance = 60
				root = {
					trigger_event_silently = {
						id = flavor_tur.125
						years = { 1 3 }
					}
				}
			}
		}
	}

	option = {
		name = flavor_tur.124.b

		trigger = {
			NOT = { has_variable = abolished_timariot_system }
		}

		if = {
			limit = {
				has_reform = government_reform:basic_timariot_system
			}
			remove_reform = government_reform:basic_timariot_system
		}

		if = {
			limit = {
				has_reform = government_reform:expanded_timariot_system
			}
			remove_reform = government_reform:expanded_timariot_system
		}

    	remove_variable = expanded_timariot_system

    	add_reform = government_reform:sekban_system

    	set_variable = tur_sekban_system

    	change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }

    	custom_tooltip = {
			text = anatolian_brigands_maybe_more_problems.tt
			random = {
				chance = 60
				root = {
					trigger_event_silently = {
						id = flavor_tur.125
						years = { 1 3 }
					}
				}
			}
		}
	}

	option = {
		name = flavor_tur.124.c

		trigger = { has_advance = bashi_bazouks }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_penalty }

		add_country_modifier = { modifier = terrified_peasants_modifier years = 15 mode = add_and_extend }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_left }

		custom_tooltip = {
			text = anatolian_brigands_no_more_problems.tt
			random = {
				chance = 33
				root = {
					trigger_event_silently = {
						id = flavor_tur.125
						years = { 1 3 }
					}
				}
			}
		}
	}

	option = {
		name = flavor_tur.124.d

		add_stability = stability_weak_bonus

		custom_tooltip = {
			text = anatolian_brigands_certainly_more_problems.tt
			random = {
				chance = 95
				root = {
					trigger_event_silently = {
						id = flavor_tur.125
						years = { 1 3 }
					}
				}
			}
		}
	}
}
```