## [flavor_eng.236] 向澳大利亚东部移民

**时间范围**：1770.1.1 - 1800.1.1，每月 1% 概率触发

**触发条件**：
- **控制澳大利亚东部地区**：`eastern_australia_area` 区域内至少有一个省份的所有者满足以下任一条件：
  - 是触发国（`root`）的附庸国。
  - 就是触发国（`root`）本身。
- **伦敦控制力不足**：`london` 省份的所有者和控制者均为触发国（`root`），且其本地控制度（`local_control`）低于最大值（`max_control`）。

**关键效果**：
- **选项 A (历史选项)**：
  - **人口迁移**：在 `eastern_australia_area` 区域内，随机选取一个满足条件（所有者为触发国或其附庸）的省份，从 `london` 省份向该省份迁移 5% 的农民人口（`pop_type:peasants`），迁移过程持续 1 个月。
  - **提升控制力**：`london` 省份的控制度获得一次显著提升（`control_severe_bonus`）。
  - **财政支出**：国库黄金减少 6。
- **选项 B**：
  - **监狱拥挤**：`london` 省份获得一个名为 `overcrowded_prisons` 的修正，持续 120 个月（若已存在则叠加并延长持续时间）。
  - **社会价值观转变**：社会价值观向“好战 vs 和解”（`belligerent_vs_conciliatory`）的右侧（即更“好战”的方向）移动一格。

**背景介绍**：
该事件模拟了18世纪后期，英国（英格兰/大不列颠）面临国内人口压力（特别是伦敦地区控制力下降）时，开始考虑向新近宣称或控制的澳大利亚东部地区进行殖民移民的历史进程。一个关键的历史选项是资助移民以缓解本土压力并巩固海外领地，而另一个选项则反映了当时将罪犯流放至海外殖民地作为替代方案的现实考量。

**完整事件代码**：
```pdx
flavor_eng.236 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.236.title
	desc = flavor_eng.236.desc

	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1770.1.1
		to = 1800.1.1
		monthly_chance = 1
	}

	trigger = {

		area:eastern_australia_area = {
			any_location_in_area = {
				OR = {
					owner ?= { is_subject_of = root }
					owner ?= root
				}
			}
		}

		location:london = {
			owner = root
			controller = root
			local_control < max_control
		}

	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		area:eastern_australia_area = {
			random_location_in_area = {
				limit = {
					OR = {
						owner ?= { is_subject_of = root }
						owner ?= root
					}
				}
				save_scope_as = target_location
			}
		}

	}

	option = {
		name = flavor_eng.236.a
		historical_option = yes

		area:eastern_australia_area = {
			random_location_in_area = {
				limit = {
					OR = {
						owner ?= root
						owner = { is_subject_of = root }
					}
				}
				add_migration = {
					owner = root
					from = location:london.province_definition
					to = this.province_definition
					type = pop_type:peasants
					amount = 0.05
					months = 1
				}
			}
		}

		location:london = {
			change_control = control_severe_bonus
		}

		change_gold_effect = { scale = -6 }

	}

	option = {
		name = flavor_eng.236.b

		location:london = {
			add_location_modifier = {
				modifier = overcrowded_prisons
				months = 120
				mode = add_and_extend
			}
		}

		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_move_to_right }

	}

	historical_info = flavor_eng.236.historical_info

}
```