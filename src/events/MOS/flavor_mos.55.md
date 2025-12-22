## flavor_mos.55 约瑟夫·沃洛茨基登场

**时间范围**：1470.1.1 - 1500.1.1，每月 5% 概率触发

**触发条件**：
*   国家宗教为正教。
*   斯特里戈尔尼克教派已启用。
*   国家拥有至少一个核心省份，该省份的主流文化语言为东斯拉夫语系，并且该省份存在信仰斯特里戈尔尼克教派的人口。

**关键效果**：
*   **历史选项 (flavor_mos.55.a)**：
    *   首都的市民与贵族阶层中，有 25% 的人口皈依斯特里戈尔尼克教派。
    *   国内所有斯特里戈尔尼克教派人口获得轻微不满惩罚。
    *   教士阶层获得大量阶层满意度加成。
    *   社会价值观向“中央集权”方向移动。
*   **选项 B (flavor_mos.55.b)**：
    *   首都的市民与贵族阶层中，有 50% 的人口皈依斯特里戈尔尼克教派。
    *   社会价值观向“地方分权”方向移动。
*   **选项 C (flavor_mos.55.c)**：
    *   *触发前提：国家拥有变量 `monastic_reformation_movement`。*
    *   首都的市民与贵族阶层中，有 15% 的人口皈依斯特里戈尔尼克教派。
    *   移除国家变量 `monastic_reformation_movement`。

**背景介绍**：
该事件模拟了15世纪末莫斯科公国（及其继承者俄罗斯）面临的一次重要宗教与社会抉择。约瑟夫·沃洛茨基（约瑟夫·沃洛茨基）是一位有影响力的东正教修士和思想家，他的登场正值斯特里戈尔尼克教派（一个强调苦修、反对教会世俗化的异见教派）在部分东斯拉夫地区传播的时期。事件迫使统治者在如何处理这一新兴教派、平衡传统教士阶层与新兴思潮、以及国家集权与地方分权之间做出选择，这些选择将对国家的宗教格局和社会结构产生深远影响。

**完整事件代码**：
```pdx
flavor_mos.55 = {
	type = country_event
	fire_only_once = yes
	title = flavor_mos.55.title
	desc = flavor_mos.55.desc

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1470.1.1
		to = 1500.1.1
		monthly_chance = 5
	}
		illustration_tags = {
		10 = angry
		10 = exterior
	}

	trigger = {

		religion = religion:orthodox

		religion:strigolniki = {
			is_religion_enabled = yes
		}

		any_core_location = {
			dominant_culture.language = language:east_slavic_language
			any_pop = { religion = religion:strigolniki }
		}

	}

	immediate = {

		capital = {
			save_scope_as = target_location
		}

		create_character = {
			first_name = name_joseph
			last_name = Volotsky
			adm = { 40 60}
			dip = { 70 90}
			mil = { 0 10 }
			female = no
			estate = estate_type:burghers_estate
			birth_date = 1439.1.1
			birth_location = location:volok
			save_scope_as = joseph_volotsky
			script = mos_joseph_volotsky
		}

		root = { save_scope_as = target_root_country }
		
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate	background = estate_type:burghers_estate }

	}

	option = {
		name = flavor_mos.55.a
		historical_option = yes

		capital = {
			every_pop = {
				limit = {
					OR = {
						pop_type = pop_type:burghers
						pop_type = pop_type:nobles
					}
					NOT = { religion = religion:strigolniki }
				}
				split_pop = { fraction = 0.25 religion = religion:strigolniki }
			}
		}

		custom_tooltip = {
			text = strigolniki_pops_tt
			every_pop = {
				limit = {
					owner ?= root
					religion = religion:strigolniki
				}
				add_pop_satisfaction = pop_satisfaction_mild_penalty
			}
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}

		custom_tooltip = flavor_mos.55.tt1
		custom_tooltip = flavor_mos.55.tt2

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.55.b

		capital = {
			every_pop = {
				limit = {
					OR = {
						pop_type = pop_type:burghers
						pop_type = pop_type:nobles
					}
					NOT = { religion = religion:strigolniki }
				}
				split_pop = { fraction = 0.50 religion = religion:strigolniki }
			}
		}

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}

		custom_tooltip = flavor_mos.55.tt1
		custom_tooltip = flavor_mos.55.tt3

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_mos.55.c
		trigger = {
			has_variable = monastic_reformation_movement
		}

		capital = {
			every_pop = {
				limit = {
					OR = {
						pop_type = pop_type:burghers
						pop_type = pop_type:nobles
					}
					NOT = { religion = religion:strigolniki }
				}
				split_pop = { fraction = 0.15 religion = religion:strigolniki }
			}
		}

		remove_variable = monastic_reformation_movement

		custom_tooltip = flavor_mos.55.tt1
		custom_tooltip = flavor_mos.55.tt4

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.55.historical_info

}
```