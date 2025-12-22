## flavor_eng.15 简·格雷的继承危机

**时间范围**：1555.1.1 - 1577.1.1（每月 20% 概率）

**触发条件**：
- 国家拥有统治者。
- 统治者或继承人中至少有一人是天主教徒。
- 国家人口中至少有1%是圣公会教徒。
- 完全拥有诺森伯兰省。
- 诺森布里亚地区内，至少有一个省份的圣公会教徒人口比例超过20%。

**关键效果**：
- **选项 A (历史选项)**：
  - 触发自定义提示 `flavor_eng.15.tt1`。
  - 触发自定义提示 `jane_grey_support_nobles_joining`：诺森布里亚地区内所有属于本国的贵族阶层、信仰圣公会的民众，其满意度将受到终极惩罚，并转而效忠于“简·格雷支持者”叛军。
  - 国家获得持续5年的修正 `grey_support`（效果可叠加并延长）。
  - 政府权力受到严重惩罚。
- **选项 B**：
  - 触发自定义提示 `flavor_eng.15.tt1`。
  - 将角色 `简·格雷` 指定为王位继承人。
  - 贵族阶层满意度受到严重惩罚。
  - 若国家信仰天主教，则额外导致神职人员阶层满意度受到严重惩罚，并触发自定义提示 `flavor_eng.15.tt2`。
- **选项 C**：
  - **触发前提**：国家已启用“秘密警察”政策，且王室阶层权力超过50%。
  - 若国家有摄政王，则由摄政王处决角色 `简·格雷`；否则由统治者处决。
  - 国家稳定度获得轻微提升。
  - 触发自定义提示 `flavor_eng.15.tt3`。

**背景介绍**：
此事件模拟了英格兰都铎王朝时期著名的“九日女王”简·格雷的继承危机。简·格雷是亨利七世的外曾孙女，在爱德华六世去世后，被新教贵族推上王位，以阻止信奉天主教的玛丽·都铎继位。事件反映了16世纪中期英格兰因宗教改革引发的王位继承冲突、新教与天主教势力的激烈斗争，以及贵族阶层在政治动荡中的关键作用。

**完整事件代码**：
```pdx
flavor_eng.15 = {
	type = country_event
	title = flavor_eng.15.title
	desc = flavor_eng.15.desc

	fire_only_once = yes

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1555.1.1
		to = 1577.1.1
		monthly_chance = 20
	}

	trigger = {
		has_ruler = yes
		OR= {
			heir ?= {
				religion = religion:catholic
			}
			ruler = { religion = religion:catholic }
		}

		"religion_percentage_in_country(religion:anglican)" > 0
		own_entire_province = province_definition:northumberland_province

		area:northumbria_area = {
			any_province_in_area = {
				religion_percentage = {
					religion = religion:anglican
					value > 0.2
				}
			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		create_character = {
			first_name = name_joanna
			dynasty = dynasty:grey_groby_dynasty
			birth_date = 1537
			female = yes
			estate = estate_type:nobles_estate
			birth_location = location:london
			religion = religion:anglican
			save_scope_as = jane_grey
			script = eng_jane_grey
		}

		create_rebel = {
			category = pretender
			name = jane_grey_support
			save_scope_as = jane_grey_support
		}

		scope:jane_grey = {
			change_character_allegiance = scope:jane_grey_support
		}

		if = {
			limit = {
				heir ?= { religion = religion:catholic }
			}
			heir = { save_scope_as = target_ruler }
		}
		else = {
			ruler = { save_scope_as = target_ruler }
		}

	}

	option = {
		name = flavor_eng.15.a
		historical_option = yes

		custom_tooltip = flavor_eng.15.tt1

		custom_tooltip = {
			text = jane_grey_support_nobles_joining
			area:northumbria_area = {
				every_location_in_area = {
					limit = { owner ?= root }
					every_pop = {
						limit = {
							owner = root
							pop_type = pop_type:nobles
							religion = religion:anglican
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:jane_grey_support
					}
				}
			}
		}

		add_country_modifier = {
			modifier = grey_support
			years = 5
			mode = add_and_extend
		}

		add_government_power = government_power_severe_penalty

	}

	option = {
		name = flavor_eng.15.b

		custom_tooltip = flavor_eng.15.tt1

		set_as_designated_heir = {
			target = scope:jane_grey
			reason = preferred_heir_of_ruler
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}

		if = {
			limit = {
				religion = religion:catholic
			}
			add_estate_satisfaction = { type = estate_type:clergy_estate
				value = estate_satisfaction_severe_penalty
			}
			custom_tooltip = flavor_eng.15.tt2
		}

	}

	option = {
		name = flavor_eng.15.c
		trigger = {
			has_policy = secret_police_policy
			"estate_power(estate_type:crown_estate)" > 0.5
		}

		if = {
			limit = {
				has_regent = yes
			}
			kill_character = {
				target = scope:jane_grey
				reason = execution
				killer = regent
			}
		}
		else = {
			kill_character = {
				target = scope:jane_grey
				reason = execution
				killer = ruler
			}
		}

		add_stability = stability_mild_bonus

		custom_tooltip = flavor_eng.15.tt3

	}

	historical_info = flavor_eng.15.historical_info

}
```