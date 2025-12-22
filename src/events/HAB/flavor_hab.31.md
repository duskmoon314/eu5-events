## flavor_hab.31 维也纳格塞拉

**时间范围**：1420.1.1 - 1450.1.1（每月 1% 概率）

**触发条件**：
- 国家拥有维也纳地区。
- 维也纳地区存在任意人口，其文化为 `ashkenazi` 或宗教为 `judaism`。

**关键效果**：
- **选项 A (历史选项)**：
  - 获得 `prestige_severe_penalty`（声望严重惩罚）。
  - 获得 `stability_mild_bonus`（稳定度小幅增益）。
  - 维也纳地区获得 `prosperity_severe_penalty`（繁荣度严重惩罚）。
  - **如果存在符合条件的邻国**：触发一次从维也纳地区到目标邻国随机地区的为期10个月的阿什肯纳兹文化人口迁移（数量为1）。
  - **如果不存在符合条件的邻国**：维也纳地区所有阿什肯纳兹文化或犹太教信仰的人口将被移除。
- **选项 B**：
  - 获得 `prestige_mild_bonus`（声望小幅增益）。
  - 获得 `stability_severe_penalty`（稳定度严重惩罚）。
  - 维也纳地区获得 `prosperity_ultimate_penalty`（繁荣度终极惩罚）。
  - 维也纳地区所有非阿什肯纳兹文化且非犹太教信仰的人口将获得 `pop_satisfaction_ultimate_penalty`（人口满意度终极惩罚）。

**背景介绍**：
“维也纳格塞拉”（Vienna Gesera）事件反映了15世纪上半叶哈布斯堡王朝统治下维也纳地区对犹太社区的政策抉择。这一时期，欧洲多地犹太社区面临驱逐、迫害或强制迁移的压力。该事件模拟了统治者面临的选择：是驱逐或迁移犹太人口以迎合部分势力并维持稳定（选项A，历史路径），还是选择包容但可能引发国内其他群体不满并损害经济（选项B）。事件中的“格塞拉”一词源于希伯来语，意为“法令”或“厄运”，常指代对犹太社区的迫害性法令。

**完整事件代码**：
```pdxscript
flavor_hab.31 = { #Vienna Gesera
	type = country_event
	title = flavor_hab.31.title
	desc = flavor_hab.31.desc

	fire_only_once = yes

	historical_info = flavor_hab.31.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1420.1.1
		to = 1450.1.1
		monthly_chance = 1
	}

	immediate = {
		location:vienna = {
			save_scope_as = root_location
		}
		if = {
			limit = {
				any_neighbor_country = {
					culture = { has_culture_group = culture_group:german_group }
					modifier:tolerance_heathen > 2
				}
			}
			save_scope_as = target_country
		}
		if = {
			limit = {
				exists = scope:target_country
			}
			scope:target_country = {
				random_owned_location = {
					save_scope_as = target_location
				}
			}
		}
	}

	trigger = {
		owns = location:vienna
		location:vienna = {
			any_pop = {
				OR = {
					culture = culture:ashkenazi
					religion = religion:judaism
				}
			}
		}
	}

	option = {
		name = flavor_hab.31.a
		historical_option = yes
		add_prestige = prestige_severe_penalty
		add_stability = stability_mild_bonus
		location:vienna = {
			change_prosperity = prosperity_severe_penalty
		}
		if = {
			limit = {
				exists = scope:target_country
			}
			add_migration = {
				owner = this
				from = scope:root_location.province_definition
				to = scope:target_location.province_definition
				culture = culture:ashkenazi
				amount = 1
				months = 10
			}
		}
		else = {
			custom_tooltip = {
				text = flavor_hab.31.a.tt
				location:vienna = {
					every_pop = {
						limit = {
							OR = {
								culture = culture:ashkenazi
								religion = religion:judaism
							}
						}
						add_pop_size = {
							value = pop_size
							multiply = -1
						}
					}
				}
			}
		}
	}

	option = {
		name = flavor_hab.31.b
		add_prestige = prestige_mild_bonus
		add_stability = stability_severe_penalty
		location:vienna = {
			change_prosperity = prosperity_ultimate_penalty
		}
		custom_tooltip = {
			text = flavor_hab.31.b.tt
			location:vienna = {
				every_pop = {
					limit = {
						owner = root
						NOT = {
							OR = {
								culture = culture:ashkenazi
								religion = religion:judaism
							}
						}
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}
	}
}
```