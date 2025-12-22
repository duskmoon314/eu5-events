## [flavor_mos.96] 阿法纳西·纳什乔金登场

**时间范围**：1625.1.1 - 1680.1.1 (每月 5% 概率触发)

**触发条件**：
- 玩家国家（`root`）拥有并控制普斯科夫地区（`location:pskov`）。
- 满足以下任一条件：
  - 已拥有“官阶表”（`table_of_ranks`）科技。
  - **未**采用“门第制度”（`the_mestnichestvo`）政府改革。

**关键效果**：
- **选项 A (历史选项)**：
  - 将创建的人物阿法纳西·纳什乔金（`scope:afanasy_nashchokin`）移至玩家国家。
  - 为该人物添加持续至多1年的“拒绝在内阁任职”（`refuses_to_serve_in_cabinet`）修正。
  - 为国家添加持续10年的“卓越外交”（`brilliant_diplomacy`）修正。
- **选项 B**：
  - **前提**：国家拥有变量 `posolsky_prikaz_established`。
  - 将目标人物（`scope:target_character`）移至玩家国家。
  - 为国家添加持续10年的“外交衙门卓越”（`posolsky_prikaz_excelling`）修正。
- **选项 C**：
  - 将目标人物（`scope:target_character`）移至玩家国家。
  - 将社会价值“资本经济 vs 传统经济”（`capital_economy_vs_traditional_economy`）向左移动（`societal_value_move_to_left`）。
- **选项 D**：
  - **隐藏效果**：静默处决人物阿法纳西·纳什乔金（`scope:afanasy_nashchokin`）。
  - 为贵族阶层（`estate_type:nobles_estate`）增加大量满意度（`estate_satisfaction_severe_bonus`）。

**背景介绍**：
该事件模拟了17世纪俄罗斯（莫斯科或俄罗斯）一位重要人物——阿法纳西·纳什乔金的登场。他出生于普斯科夫，是一位能力出众的贵族。事件的触发与国家对普斯科夫的控制以及其官僚体制的改革（采用官阶表或废除传统的门第制度）密切相关。玩家面临的选择涉及如何任用这位人才：是遵循历史轨迹让他为国家外交带来卓越贡献，还是根据不同的政治环境（如已建立外交衙门）让他发挥特定作用，亦或是利用他的影响力推动经济改革，甚至为了安抚传统贵族而牺牲他。

**完整事件代码**：
```pdx
flavor_mos.96 = {
	type = country_event

	title = flavor_mos.96.title
	desc = flavor_mos.96.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1625.1.1
		to = 1680.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {

		location:pskov = {
			owner = root
			controller = root
		}

		OR = {
			has_advance = table_of_ranks
			NOT = {
				has_reform = government_reform:the_mestnichestvo
			}
		}

	}

	immediate = {

		create_character = {
			first_name = name_athanasius
			last_name = Nashchokin
			estate = estate_type:nobles_estate
			adm = 80
			dip = 51
			mil = 32
			birth_date = 1605.1.1
			birth_location = location:pskov
			save_scope_as = afanasy_nashchokin
			script = mos_afanasy_nashchokin
			create_in_limbo = yes
		}

		location:polotsk = {
			save_scope_as = target_location
		}

		root = { save_scope_as = target_root_country }

		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mos.96.a
		historical_option = yes

		scope:afanasy_nashchokin = {
			move_country = root
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}

		add_country_modifier = {
			modifier = brilliant_diplomacy
			years = 10
			mode = add_and_extend
		}

		custom_tooltip = flavor_mos.96.tt2

		ai_chance = {
			factor = 1
		}

	}

	option = {
		name = flavor_mos.96.b
		trigger = {
			has_variable = posolsky_prikaz_established
		}

		scope:target_character = { move_country = root }

		add_country_modifier = {
			modifier = posolsky_prikaz_excelling
			years = 10
			mode = add_and_extend
		}

		custom_tooltip = flavor_mos.96.tt3

		ai_chance = {
			factor = 0.5
		}

	}

	option = {
		name = flavor_mos.96.c

		scope:target_character = { move_country = root }
		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_move_to_left
		}

		custom_tooltip = flavor_mos.96.tt4

		ai_chance = {
			factor = 0.5
		}

	}

	option = {
		name = flavor_mos.96.d

		hidden_effect = { kill_character_silently = scope:afanasy_nashchokin }

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_bonus
		}

		custom_tooltip = flavor_mos.96.tt5

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.96.historical_info

}
```