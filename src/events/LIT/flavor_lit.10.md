## [flavor_lit.10] 立陶宛与莫斯科的联姻提议

**时间范围**：1355.1.1 - 1365.1.1（每月 3% 概率触发）

**触发条件**：
- **立陶宛**：
  - 拥有变量 `lit_pretending_to_convert_variable`
  - 不拥有变量 `lit_enable_conversion_to_catholicism_variable`
  - 宗教不属于基督教组
  - 未处于战争状态
  - 不是附属国
  - 拥有统治者
  - 统治者有可用的联姻位，且未被禁止联姻
- **莫斯科**：
  - 不是立陶宛的敌人或宿敌
  - 不是附属国
  - 未处于战争状态
  - 统治者或摄政拥有至少一名符合以下条件的子女：
    - 在世且成年
    - 有可用的联姻位
    - 与立陶宛统治者性别不同
    - 不是立陶宛统治者的近亲
    - 未被禁止联姻

**关键效果**：
- **选项 A (flavor_lit.10.a)**：
  - **历史选项**
  - 获得政府权力极端惩罚
  - 如果立陶宛统治者的母亲在世且属于立陶宛，则显示自定义提示 `target_character3_is_scorned_tt`
- **选项 B (flavor_lit.10.b)**：
  - 触发莫斯科的事件 `flavor_lit.13`

**背景介绍**：
在14世纪中叶，立陶宛大公国正处于扩张和巩固的关键时期。作为欧洲最后一个主要的异教国家，立陶宛面临着来自西方基督教邻国（如条顿骑士团）和东方东正教国家（如莫斯科公国）的双重压力。为了寻求战略稳定、避免被孤立并可能获得领土利益，立陶宛统治者考虑与莫斯科公国进行政治联姻。这一事件反映了立陶宛在基督教世界边缘的复杂外交博弈，以及其统治者试图通过家族联盟来平衡各方势力、确保国家生存与发展的努力。选择接受联姻可能带来内部政治代价，而拒绝则可能引发莫斯科方面的反应。

**完整事件代码**：
```eu5
flavor_lit.10 = {
	hide_portraits = yes
	type = country_event

	title = flavor_lit.10.title
	desc = flavor_lit.10.desc
	historical_info = flavor_lit.10.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = LIT
		from = 1355.1.1
		to = 1365.1.1
		monthly_chance = 3
	}

	trigger = {
		c:LIT = {
			has_variable = lit_pretending_to_convert_variable
			NOT = { has_variable = lit_enable_conversion_to_catholicism_variable }
			NOT = { religion.group = religion_group:christian }
			at_war = no
			is_subject = no
			has_ruler = yes
			ruler = {
				has_available_marriage_slot = yes
				modifier:blocked_from_marriage = no
			}
		}
		c:MOS = {
			NOR = {
				is_enemy_of = root
				is_rival_of = root
			}
			is_subject = no
			at_war = no
			ruler_or_regent = {
				any_child = {
					is_alive = yes
					is_adult = yes
					has_available_marriage_slot = yes
					NOT = { is_same_gender = c:LIT.ruler }
					NOT = { is_close_relative = c:LIT.ruler }
					modifier:blocked_from_marriage = no
				}
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character1
		}
		c:MOS = {
			ruler = {
				save_scope_as = target_character2
				random_child = {
					limit = {
						is_alive = yes
						is_adult = yes
						has_available_marriage_slot = yes
						NOT = { is_same_gender = c:LIT.ruler }
						NOT = { is_close_relative = c:LIT.ruler }
						modifier:blocked_from_marriage = no
					}
					save_scope_as = target_character4
				}
			}
		}
		if = {
			limit = {
				ruler.mother = {
					is_alive = yes
					owner = root
				}
			}
			ruler.mother = { save_scope_as = target_character3 }
		}
	}

	option = {
		name = flavor_lit.10.a

		historical_option = yes

		add_government_power = government_power_extreme_penalty
		if = {
			limit = {
				exists = scope:target_character3
			}
			custom_tooltip = target_character3_is_scorned_tt
		}
	}

	option = {
		name = flavor_lit.10.b

		c:MOS = {
			trigger_event_non_silently = flavor_lit.13
		}
	}
}
```