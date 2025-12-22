## flavor_hab.84 博奇考伊起义

**时间范围**：1600.1.1 - 1630.1.1（每月 10% 概率）

**触发条件**：
- 拥有斯洛伐克地区（`area:slovakia_area`）至少 20 个省份。
- 宗教改革中，加尔文宗（`religion:calvinist`）已启用。
- 未实施“宗教宽容”（`government_reform:religious_tolerance`）政府改革。
- 在斯洛伐克地区，至少有一个由本国拥有的省份中存在信仰加尔文宗的人口。

**关键效果**：
- **历史选项**（`flavor_hab.84.a`）：
  - 在斯洛伐克地区所有省份中，所有贵族人口（`pop_type:nobles`）以及信仰路德宗（`religion:lutheran`）或加尔文宗（`religion:calvinist`）的人口，其满意度将受到“终极惩罚”级别的降低，并转而效忠于“博奇考伊起义”叛军。
  - 使“博奇考伊起义”叛军的进度增加 0.5。
  - 使社会价值观向“去中心化”方向移动。
  - 设置变量 `hab_bethlen_uprising`。
- **选项**（`flavor_hab.84.b`）：
  - 在斯洛伐克地区所有省份中，控制度将受到“严重惩罚”级别的降低。
  - 正统性将受到“严重惩罚”级别的降低。
  - 摧毁“博奇考伊起义”叛军。

**背景介绍**：
该事件模拟了17世纪初哈布斯堡王朝统治下的匈牙利地区，由斯蒂芬·博奇考伊领导的贵族起义。起义的根源在于哈布斯堡中央政府对匈牙利贵族特权的侵蚀以及对新教（特别是加尔文宗）的宗教压迫。博奇考伊作为一位匈牙利贵族和加尔文宗信徒，联合了不满的贵族和新教势力，在斯洛伐克等地区发动了大规模的反抗，旨在争取地方自治和宗教自由，对哈布斯堡的统治构成了严重挑战。

**完整事件代码**：
```pdx
flavor_hab.84 = { #Bocskais Uprising
	type = country_event
	title = flavor_hab.84.title
	desc = flavor_hab.84.desc

	historical_info = flavor_hab.84.historical_info

	dynamic_historical_event = {
		tag = HAB
		tag = HUN
		from = 1600.1.1
		to = 1630.1.1
		monthly_chance = 10
	}

	trigger = {
		any_owned_location = {
			area = area:slovakia_area
			count >= 20
		}
		religion:calvinist = {
			is_religion_enabled = yes
		}
		NOT = { has_reform = government_reform:religious_tolerance }
		area:slovakia_area = {
			any_location_in_area = {
				owner = root
				any_pop = {
					religion = religion:calvinist
				}
			}
		}
	}

	fire_only_once = yes


	immediate = {
		create_character = {
			first_name = name_stephen
			adm = { 30 50 }
			dip = { 20 40 }
			mil = { 40 80 }
			birth_date = 1557.1.1
			birth_location = location:cluj
			religion = religion:calvinist
			culture = culture:hungarian
			dynasty = dynasty:bocskai_dynasty
			estate = estate_type:nobles_estate
			create_in_limbo = yes
			script = hab_bocskai
			save_scope_as = target_character
		}
		create_rebel = {
			category = estate
			estate = nobles_estate
			name = bocskai_uprising
			save_scope_as = bocskai_uprising_scope
		}
	}

	option = {
		name = flavor_hab.84.a
		historical_option = yes
		custom_tooltip = {
			text = flavor_hab.84.a.tt
			every_owned_location = {
				limit = {
					area = area:slovakia_area
				}
				every_pop = {
					limit = {
						owner = root
						OR = {
							pop_type = pop_type:nobles
							religion = religion:lutheran
							religion = religion:calvinist
						}
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
					change_pop_allegiance = scope:bocskai_uprising_scope
				}
			}
		}

		scope:bocskai_uprising_scope = { add_rebel_progress = 0.5 }

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }

		set_variable = hab_bethlen_uprising
	}

	option = {
		name = flavor_hab.84.b
		custom_tooltip = {
			text = flavor_hab.84.b.tt
			every_owned_location = {
				limit = {
					area = area:slovakia_area
				}
				change_control = control_severe_penalty
			}
		}

		add_legitimacy = legitimacy_severe_penalty
		destroy_rebel = scope:bocskai_uprising_scope
	}
}
```