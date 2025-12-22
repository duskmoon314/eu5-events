## [flavor_chi_dai.7] 胡季犛事件

**时间范围**：1410.1.1 - 1440.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有变量 `has_province_of_jiaozhi`。

**关键效果**：
- **选项 A (AI选择概率 66%)**：
  1. 在红河三角洲地区，为人口最多的3个本国省份添加省份修正 `chi_vietnamese_assimilation`（替换模式）。
  2. 在24个月内，从目标省份定义向本国首都省份定义迁移0.1人口。
  3. 为文化 `vietnamese_culture` 添加文化传统 `cultural_influence_extreme_penalty`。
- **选项 B (AI选择概率 33%)**：
  1. 使社会价值观 `centralization_vs_decentralization` 向“右”（即分权方向）发生小幅移动。

**背景介绍**：
此事件模拟了明朝初期与越南（安南）地区，特别是与胡季犛（胡朝建立者）相关的历史互动。事件时间范围覆盖了胡季犛掌权、建立胡朝（1400-1407年）及其后明朝介入的时期。选项反映了明朝对越南北部（交趾）地区可能采取的两种不同策略：一是加强文化同化与人口控制（选项A），二是调整内部治理方式，给予地方更多自主权（选项B）。

**完整事件代码**：
```pdx
flavor_chi_dai.7 = {
	type = country_event
	title = flavor_chi_dai.7.title
	desc = flavor_chi_dai.7.desc
	historical_info = flavor_chi_dai.ho_quy_ly_historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1410.1.1
		to = 1440.1.1
		monthly_chance = 10
	}

	trigger = {
		has_variable = has_province_of_jiaozhi
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		remove_variable = has_province_of_jiaozhi
		area:red_river_delta_area = {
			random_province_definition_in_area = {
				limit = {
					any_province_in_province_definition = {
						owner = ROOT
					}
				}
				save_scope_as = target_province_definition
			}
		}
	}

	option = {
		name = flavor_chi_dai.7.a

		ai_chance = {
			factor = 0.66
		}
		
		area:red_river_delta_area = {
			ordered_province_in_area = {
				limit = {
					owner ?= ROOT
				}
				order_by = population
				max = 3
				add_province_modifier = {
					mode = replace
					modifier = chi_vietnamese_assimilation
				}
			}
		}

		add_migration = {
			amount = 0.1
			months = 24
			from = scope:target_province_definition
			owner = ROOT
			to = capital.province_definition
		}

		culture:vietnamese_culture = {
			add_cultural_tradition = cultural_influence_extreme_penalty
		}
	}

	option = {
		name = flavor_chi_dai.7.b

		ai_chance = {
			factor = 0.33
		}
	
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_minor_move_to_right
		}
	}
}
```