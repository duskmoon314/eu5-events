## flavor_hab.17 萨尔茨堡驱逐路德宗信徒

**时间范围**：1700.1.1 - 1750.1.1（每月 2% 概率）

**触发条件**：
- 国家宗教为 `religion:catholic`（天主教）。
- 完全控制 `area:salzburg_area`（萨尔茨堡地区）。
- 在萨尔茨堡地区内，至少有一个省份的路德宗（`religion:lutheran`）信徒比例大于 0。

**关键效果**：
- **选项 A（历史选项）**：
  - 社会价值观 `traditionalist_vs_innovative` 向左轻微移动（`societal_value_minor_move_to_left`）。
  - 隐藏效果：
    1. 在萨尔茨堡地区，所有路德宗人口中有 10% 改信天主教。
    2. 在萨尔茨堡地区内所有拥有路德宗信徒的省份，触发持续 60 个月的移民流：
       - 路德宗信徒向三个预设的逃亡目标省份迁移，每个迁移流的强度为 0.200。
       - 三个逃亡目标省份分别为：喀尔巴阡地区（`region:carpathia_region`）内一个非本国且已被发现的省份，以及北德意志地区（`region:north_german_region`）内两个非本国、主流宗教为路德宗且已被发现的省份。
- **选项 B**：
  - 社会价值观 `traditionalist_vs_innovative` 向右轻微移动（`societal_value_minor_move_to_right`）。
  - 教士阶层（`estate_type:clergy_estate`）满意度遭受极端惩罚（`estate_satisfaction_extreme_penalty`）。

**背景介绍**：
该事件模拟了历史上在萨尔茨堡大主教区（后为萨尔茨堡选侯国）发生的驱逐路德宗信徒的事件。作为天主教势力的核心区域，萨尔茨堡的统治者曾多次试图清除境内的新教（尤其是路德宗）影响。在18世纪上半叶，随着反宗教改革运动的深入和中央集权的加强，当局加大了对非天主教徒的迫害力度，导致大量路德宗信徒被迫改宗或流亡他乡，主要前往北德意志等新教占主导的地区。

**完整事件代码**：
```pdx
flavor_hab.17 = { #Expulsion of Lutherans in Salzburg
	hide_portraits = yes
	type = country_event
	title = flavor_hab.17.title
	desc = flavor_hab.17.desc
	historical_info = flavor_hab.17.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		tag = SLZ
		from = 1700.1.1
		to = 1750.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }

		region:carpathia_region = {
			random_location_in_region = {
				limit = {
					owner != root
					is_discovered_by = root
				}
				save_scope_as = escape_target1
			}
		}
		region:north_german_region = {
			random_location_in_region = {
				limit = {
					owner != root
					dominant_religion = religion:lutheran
					is_discovered_by = root
				}
				save_scope_as = escape_target2
			}
		}
		region:north_german_region = {
			random_location_in_region = {
				limit = {
					owner != root
					dominant_religion = religion:lutheran
					is_discovered_by = root
				}
				save_scope_as = escape_target3
			}
		}
	}

	trigger = {
		religion = religion:catholic
		own_entire_area = area:salzburg_area
		any_province = {
			area = area:salzburg_area
			religion_percentage = {
				religion = religion:lutheran
				value > 0
			}
		}
	}

	option = {
		name = flavor_hab.17.a
		historical_option = yes

		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_left }

		custom_tooltip = flavor_hab.17.a.tt
		hidden_effect = {
			area:salzburg_area  = {
				every_location_in_area = {
					every_pop = {
						limit = {
							religion = religion:lutheran
						}
						split_pop = {
							fraction = 0.1
							religion = religion:catholic
						}
					}
				}
			}
			every_province = {
				limit = {
					area = area:salzburg_area
					religion_percentage = {
						religion = religion:lutheran
						value > 0
					}
				}
				add_migration = {
					owner = prev
					from = this.province_definition
					to = scope:escape_target1.province_definition
					religion = religion:lutheran
					amount = 0.200
					months = 60
				}
				add_migration = {
					owner = prev
					from = this.province_definition
					to = scope:escape_target2.province_definition
					religion = religion:lutheran
					amount = 0.200
					months = 60
				}
				add_migration = {
					owner = prev
					from = this.province_definition
					to = scope:escape_target3.province_definition
					religion = religion:lutheran
					amount = 0.200
					months = 60
				}
			}
		}
	}

	option = {
		name = flavor_hab.17.b

		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_right }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }
	}
}
```