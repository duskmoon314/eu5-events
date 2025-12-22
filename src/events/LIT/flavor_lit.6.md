## flavor_lit.6 立陶宛的宗教抉择

**时间范围**：1340.1.1 - 1355.1.1（每月 2% 概率触发）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 国家不是附庸国（`is_subject = no`）。
- 国家的宗教**不属于**基督教组（`NOT = { religion.group = religion_group:christian }`）。
- 教宗国（`c:PAP`）存在（`country_exists = c:PAP`）。

**关键效果**：
- **选项 A (flavor_lit.6.a)**
  - **历史选项**：是（`historical_option = yes`）。
  - 核心效果：添加巨额政府权力惩罚（`add_government_power = government_power_extreme_penalty`）。
  - 隐藏效果：设置一个名为 `lit_pretending_to_convert_variable` 的变量，持续80年。

- **选项 B (flavor_lit.6.b)**
  - 核心效果：添加巨额政府权力惩罚（`add_government_power = government_power_extreme_penalty`）和轻度稳定度惩罚（`add_stability = stability_mild_penalty`）。
  - 隐藏效果：设置一个名为 `lit_genuine_conversion` 的变量，持续80年。

- **选项 C (flavor_lit.6.c)**
  - **触发前提**：国家宗教**不是**天主教（`NOT = { religion = religion:catholic }`）。
  - 核心效果：所有信仰天主教的邻国对本国产生负面看法（`add_opinion`，使用 `religious_friction_modifier` 修正）。
  - 隐藏效果：设置一个名为 `lit_stayed_pagan_variable` 的变量，持续80年。

**背景介绍**：
14世纪中叶，立陶宛大公国是欧洲最后一个主要的异教国家，面临着来自西方基督教世界，尤其是条顿骑士团和教宗国的巨大压力。为了巩固政权、寻求国际承认或避免十字军征讨，立陶宛的统治者们不得不考虑宗教皈依的问题。这个事件模拟了立陶宛大公在面对基督教化压力时所做出的关键抉择，这些选择将深远影响国家的内政稳定、国际关系以及未来的历史轨迹。

**完整事件代码**：
```pdx
flavor_lit.6 = {
	hide_portraits = yes
	type = country_event

	title = flavor_lit.6.title
	desc = flavor_lit.6.desc
	historical_info = flavor_lit.6.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = LIT
		from = 1340.1.1
		to = 1355.1.1
		monthly_chance = 2
	}

	trigger = {
		at_war = no
		is_subject = no
		NOT = { religion.group = religion_group:christian }
		country_exists = c:PAP
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= { save_scope_as = target_character1 }
		c:PAP = { ruler_or_regent ?= { save_scope_as = target_character2 } }
	}

	option = {
		name = flavor_lit.6.a

		historical_option = yes
		add_government_power = government_power_extreme_penalty
		hidden_effect = {
			set_variable = {
				name = lit_pretending_to_convert_variable
				years = 80
			}
		}

	}

	option = {
		name = flavor_lit.6.b

		add_government_power = government_power_extreme_penalty
		add_stability = stability_mild_penalty
		hidden_effect = {
			set_variable = {
				name = lit_genuine_conversion
				years = 80
			}
		}
	}

	option = {
		name = flavor_lit.6.c

		trigger = {
			NOT = { religion = religion:catholic }
		}
		hidden_effect = {
			set_variable = {
				name = lit_stayed_pagan_variable
				years = 80
			}
		}
		custom_tooltip = {
			text = neighbor_catholics_lose_opinion_tt
			every_neighbor_country = {
				limit = {
					religion = religion:catholic
				}
				add_opinion = {
					target = root
					modifier = religious_friction_modifier
				}
			}
		}
	}

	after = {
		c:PAP = { trigger_event_non_silently = flavor_lit.7 }
	}
}
```