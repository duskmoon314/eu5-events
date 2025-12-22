## flavor_lit.1 立陶宛路德宗传播

**时间范围**：1550.1.1 - 1600.1.1（每月 5% 概率）

**触发条件**：
- 国家为立陶宛（`tag = LIT`）。
- 国家内路德宗人口占比大于0%（`"religion_percentage_in_country(religion:lutheran)" > 0`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 在基督教省份中，大量人口将皈依路德宗。
  - 所有路德宗人口获得 `pop_satisfaction_extreme_bonus`（极度满意加成）。
  - 社会价值观 `spiritualist_vs_humanist` 向“右”（灵性主义）方向发生 `societal_value_huge_move_to_right`（巨大移动）。
  - 损失 `government_power_extreme_penalty`（极大量的政府权力）。
  - 损失 `religious_influence_extreme_penalty`（极大量的宗教影响力）。

- **选项 B**：
  - 在基督教省份中，大量人口将皈依路德宗。
  - 所有路德宗人口受到 `pop_satisfaction_extreme_penalty`（极度满意惩罚）。
  - 社会价值观 `spiritualist_vs_humanist` 向“左”（人文主义）方向发生 `societal_value_huge_move_to_left`（巨大移动）。
  - 获得 `government_power_extreme_bonus`（极大量的政府权力）。
  - 获得 `religious_influence_weak_bonus`（少量的宗教影响力）。

**背景介绍**：
在16世纪中后期，宗教改革浪潮席卷欧洲。立陶宛大公国作为当时欧洲最大的国家之一，其境内拥有多元的宗教和民族构成。随着路德宗思想从德意志地区传入，立陶宛的贵族和市民阶层中开始出现新教信徒。这一事件模拟了路德宗在立陶宛的传播过程，以及统治阶层对此可能采取的两种截然不同的应对策略：是顺应改革潮流，还是压制新教以维护传统秩序。

**完整事件代码**：
```pdx
flavor_lit.1 = {
	type = country_event
	title = flavor_lit.1.title
	desc = flavor_lit.1.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = LIT
		from = 1550.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	trigger = {
		"religion_percentage_in_country(religion:lutheran)" > 0
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ordered_owned_location = {
			limit = {
				NOT = { has_building = building_type:lutheran_preachers }
			}

			order_by = population

			max = {
				value = 1
				add = {
					value = num_locations
					divide = 5
				}
			}
			every_pop = {
				limit = {
					NOT = { religion = religion:lutheran }
					religion.group = religion_group:christian
				}
				split_pop = {
					fraction = 0.10
					religion = religion:lutheran
				}
			}
		}
	}

	option = {
		name = flavor_lit.1.a
		historical_option = yes

		custom_tooltip = many_pops_will_become_lutheran_in_christian_locations_tt

		custom_tooltip = {
			text = lutheran_pops_gain_25_satisfaction
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						religion = religion:lutheran
					}
				}
				every_pop = {
					limit = {
						owner = root
						religion = religion:lutheran
					}
					add_pop_satisfaction = pop_satisfaction_extreme_bonus
				}
			}
		}
		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_huge_move_to_right
		}
		add_government_power = government_power_extreme_penalty
		add_religious_influence_if_valid = { VALUE = religious_influence_extreme_penalty }
	}
	option = {
		name = flavor_lit.1.b
		custom_tooltip = many_pops_will_become_lutheran_in_christian_locations_tt

		custom_tooltip = {
			text = lutheran_pops_lose_33_satisfaction
			every_owned_location = {
				limit = {
					any_pop = {
						owner = root
						religion = religion:lutheran
					}
				}
				every_pop = {
					limit = {
						owner = root
						religion = religion:lutheran
					}
					add_pop_satisfaction = pop_satisfaction_extreme_penalty
				}
			}
		}
		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_huge_move_to_left
		}
		add_government_power = government_power_extreme_bonus
		add_religious_influence_if_valid = { VALUE = religious_influence_weak_bonus }
	}
}
```