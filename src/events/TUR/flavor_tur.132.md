## flavor_tur.132 包税制改革

**时间范围**：1637.1.1 - 1837.1.1，每月 5% 概率触发

**触发条件**：
- 国家已拥有 `ottoman_tax_farming` 科技。
- 内阁中至少有一位拥有 `head_of_the_cabinet_modifier` 头衔且行政能力（`adm`）不低于 50 的人物。

**关键效果**：
- **选项 A (历史选项)**：
  - 社会价值观 `capital_economy_vs_traditional_economy` 大幅向左移动。
  - 社会价值观 `centralization_vs_decentralization` 大幅向右移动。
  - 设置变量 `tur_malikane = 1`，并显示自定义提示 `malikane_available.tt`。
  - 国家稳定度受到小幅惩罚。
- **选项 B**：
  - 国家黄金收入增加 5%。
  - 国家稳定度获得小幅增益。
  - 社会价值观 `capital_economy_vs_traditional_economy` 极小幅向右移动。

**背景介绍**：
该事件模拟了奥斯曼帝国在17至19世纪期间对包税制（Tax Farming）进行改革的决策点。包税制是帝国重要的财政体系，但随着时间的推移，其效率低下和腐败问题日益凸显。改革者试图通过调整税收管理模式，在增加中央财政收入、加强集权与维持传统地方经济模式之间寻求平衡。不同的选择将深刻影响帝国的经济结构、中央集权程度和社会稳定。

**完整事件代码**：
```pdx
flavor_tur.132 = { #The Tax Farming Reform
	type = country_event
	title = flavor_tur.132.title
	desc = flavor_tur.132.desc

	historical_info = flavor_tur.132.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_advance = ottoman_tax_farming

		any_cabinet_character = {
			has_character_modifier = head_of_the_cabinet_modifier
			adm >= 50
		}
	}

	immediate = {

		random_cabinet_character = {
			limit = {
				AND = {
					has_character_modifier = head_of_the_cabinet_modifier
					adm >= 60
				}
			}
			save_scope_as = grand_vizier
		}
	}

	option = {
		name = flavor_tur.132.a
		historical_option = yes

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_large_move_to_left }

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_large_move_to_right }

		set_variable = { name = tur_malikane value = 1 }
		custom_tooltip = malikane_available.tt

		add_stability = stability_weak_penalty
	}

	option = {
		name = flavor_tur.132.b

		change_gold_effect = { scale = 5 }

		add_stability = stability_weak_bonus

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_tiny_move_to_right }
	}
}
```