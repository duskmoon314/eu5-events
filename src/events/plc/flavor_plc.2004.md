## flavor_plc.2004 库尔兰公国的建立

**时间范围**：1337.4.1 - 1821.1.1（每月 10% 概率）

**触发条件**：
- 库尔兰（`c:KUR`）必须存在。
- 库尔兰是AI控制的国家，并且是事件触发国（波兰或波兰-立陶宛联邦）的附属国，**或者** 库尔兰不存在。
- 事件触发国当前未处于战争状态。
- 省份定义 `courland_province`（库尔兰省）中，至少50%的地点由事件触发国或其附属国拥有。

**关键效果**：
- **选项 A (历史选项)**：
  - 将列表 `provinces_to_cede_to_KUR` 中的所有省份的所有权转移给库尔兰，并使其成为核心省份。
  - 使库尔兰成为事件触发国的附庸国（`subject_type:vassal`）。
  - 为库尔兰添加国家修正 `plc_kurland_colonial_ambitions`。
- **选项 B**：
  - 为事件触发国增加少量威望（`prestige_mild_bonus`）。

**背景介绍**：
该事件模拟了历史上波兰-立陶宛联邦与库尔兰公国之间关系的建立。库尔兰公国是位于波罗的海东岸的一个德意志贵族统治的公国，在16世纪中叶从条顿骑士团领地演变而来。波兰-立陶宛联邦通过《维尔纽斯条约》承认了库尔兰公国的存在，并使其成为自己的附庸，同时库尔兰也保留了相当程度的自治权。这一安排使得库尔兰得以在波兰的保护下，在17世纪发展出短暂的殖民野心。

**完整事件代码**：
```eu5
flavor_plc.2004 = {
	type = country_event
	title = flavor_plc.2004.title
	desc = flavor_plc.2004.desc
	historical_info = flavor_plc.2004.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1337.4.1
		to = 1821.1.1
		monthly_chance = 10
	}

	trigger = {
		exists = c:KUR
		OR = {
			c:KUR = {
				is_ai = yes
				is_subject_of = ROOT
			}
			NOT = { country_exists = c:KUR }
		}
		at_war = no
		province_definition:courland_province = {
			any_location_in_province_definition = {
				percent >= 0.5
				is_owned_by_target_or_subject = { owner = ROOT }
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		province_definition:courland_province = {
			every_province_in_province_definition = {
				limit = {
					is_owned_by_target_or_subject = { owner = ROOT }
					owner != c:KUR
				}
				add_to_list = provinces_to_cede_to_KUR
			}
		}
		province_definition:semigalia_province = {
			every_province_in_province_definition = {
				limit = {
					is_owned_by_target_or_subject = { owner = ROOT }
					owner != c:KUR
				}
				add_to_list = provinces_to_cede_to_KUR
			}
		}
		c:KUR = {
			save_scope_as = target_country
		}
	}

	option = {
		name = flavor_plc.2004.a

		historical_option = yes

		every_in_list = {
			list = provinces_to_cede_to_KUR
			change_province_owner = scope:target_country
			change_province_integration = core
		}

		scope:target_country = {
			make_subject_of = {
				target = ROOT
				type = subject_type:vassal
			}

			add_country_modifier = {
				mode = add_and_extend
				modifier = plc_kurland_colonial_ambitions
			}
		}
	}

	option = {
		name = flavor_plc.2004.b

		add_prestige = prestige_mild_bonus
	}
}
```