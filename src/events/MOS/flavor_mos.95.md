## flavor_mos.95 莫斯科艺术赞助

**时间范围**：1648.1.1 - 1680.1.1，每月 5% 概率触发

**触发条件**：
- 玩家国家拥有并控制卡卢加地区。
- 人物 `mos_simon_ushakov` 或 `mos_simon_sitnianowicz` 中至少有一人存活。

**关键效果**：
- **选项 A (历史选项)**：
    - 人物 `bogdan_khitrovo` 加入玩家国家，并获得持续1年的“拒绝在内阁任职”修正。
    - 若人物 `simon_ushakov` 存活，其艺术家技能提升0.03。
    - 若人物 `simon_sitnianowicz` 存活，其艺术家技能提升0.03。
    - 国家获得持续10年的“艺术鼓励”修正。
    - 若玩家拥有并控制莫斯科地区，且该地区拥有至少1级的“斯特罗加诺夫圣像画学校”建筑，则文化获得“温和增益”文化传统。
- **选项 B**：
    - 触发条件：国家拥有“普里卡兹改革”政府改革。
    - 人物 `bogdan_khitrovo` 加入玩家国家。
    - 国家获得持续10年的“成就卓著的监督”修正。
- **选项 C**：
    - 人物 `bogdan_khitrovo` 加入玩家国家。
    - 秘密处决人物 `simon_sitnianowicz`。
    - 社会价值观“传统主义 vs 创新”向左（创新方向）移动。

**背景介绍**：
该事件模拟了17世纪中叶莫斯科公国/俄罗斯帝国对艺术领域的关注与赞助。事件围绕关键人物博格丹·希特罗沃的登场展开，其决策将影响国内艺术家的成长、文化传统的发展以及政府管理效率，反映了当时俄罗斯在西方影响与本土传统之间的抉择。

**完整事件代码**：
```pdx
flavor_mos.95 = {
	type = country_event

	title = flavor_mos.95.title
	desc = flavor_mos.95.desc
	image = "gfx/interface/illustrations/institutions/renaissance.dds"

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1648.1.1
		to = 1680.1.1
		monthly_chance = 5
	}

	trigger = {

		location:kaluga = {
			owner = root
			controller = root
		}

		OR = {
			character:mos_simon_ushakov ?= {
				is_alive = yes
			}
			character:mos_simon_sitnianowicz ?= {
				is_alive = yes
			}
		}

	}

	immediate = {

		create_character = {
			first_name = name_bogdan
			last_name = Khitrovo
			estate = estate_type:nobles_estate
			adm = 40
			dip = 45
			mil = 34
			birth_date = 1615.1.1
			birth_location = location:polotsk
			save_scope_as = bogdan_khitrovo
			script = mos_bogdan_khitrovo
			create_in_limbo = yes
		}

		character:mos_simon_ushakov ?= {
			save_scope_as = simon_ushakov
		}

		character:mos_simon_sitnianowicz ?= {
			save_scope_as = simon_sitnianowicz
		}

		location:polotsk = {
			save_scope_as = target_location
		}

	}

	option = {
		name = flavor_mos.95.a
		historical_option = yes

		scope:bogdan_khitrovo = {
			move_country = root
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}
		if = {
			limit = {
				scope:simon_ushakov ?= {
					is_alive = yes
				}
			}
			scope:simon_ushakov ?= {
				add_artist_skill = 0.03
			}
		}

		if = {
			limit = {
				scope:simon_sitnianowicz ?= {
					is_alive = yes
				}
			}
			scope:simon_sitnianowicz ?= {
				add_artist_skill = 0.03
			}
		}

		add_country_modifier = {
				modifier = artistic_encouragement
				years = 10
				mode = add_and_extend
		}

		custom_tooltip = flavor_mos.95.tt2

		if = {
			limit = {
				location:moscow = {
					owner = root
					controller = root
					has_building_with_at_least_one_level = stroganov_school_of_iconic_art
				}
			}
			culture = {
				add_cultural_tradition = cultural_tradition_mild_bonus
			}
			custom_tooltip = flavor_mos.95.tt3
		}

		ai_chance = {
			factor = 1
		}

	}

	option = {
		name = flavor_mos.95.b
		trigger = {
			has_reform = government_reform:prikazi_reform
		}

		scope:bogdan_khitrovo = { move_country = root }

		add_country_modifier = {
			modifier = accomplished_overseeing
			years = 10
			mode = add_and_extend
		}

		custom_tooltip = flavor_mos.95.tt4

		ai_chance = {
			factor = 0.5
		}

	}

	option = {
		name = flavor_mos.95.c

		hidden_effect = { kill_character_silently = scope:simon_sitnianowicz }
		scope:bogdan_khitrovo = { move_country = root }

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.95.historical_info

}
```