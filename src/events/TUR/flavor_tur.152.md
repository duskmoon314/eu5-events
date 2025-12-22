## flavor_tur.152 红币危机

**时间范围**：1637.1.1 - 1737.1.1（每月 15% 概率）
**触发条件**：
- 社会思潮“重商主义 vs 自由贸易”值大于 -75。
- 满足以下任一条件组合：
  1. 稳定度低于 80 **且** 通货膨胀率高于 0.1。
  2. 稳定度低于 80 **且** 月度收支低于 10 **且** 国库资金少于月度贸易与税收收入的 10 倍 **且** 拥有至少 1 笔贷款。
  3. 稳定度低于 80 **且** 处于战争状态 **且** 国库资金少于月度贸易与税收收入的 10 倍。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加严重通货膨胀。
  - 国库资金增加 12 倍。
  - 稳定度小幅下降。
  - 社会思潮“重商主义 vs 自由贸易”大幅向左（重商主义）移动。
  - 社会思潮“开放 vs 封闭”小幅向右（封闭）移动。
  - 获得国家修正“禁止外国铸币”，持续 10 年（可叠加延长）。
- **选项 B**：
  - 增加轻度通货膨胀。
  - 稳定度小幅提升。
  - 社会思潮“重商主义 vs 自由贸易”小幅向右（自由贸易）移动。

**背景介绍**：
在17至18世纪，奥斯曼帝国面临严重的货币危机。大量外国铸币（尤其是欧洲的“红币”）涌入帝国市场，导致本国货币贬值、通货膨胀加剧，并严重扰乱了经济秩序。帝国政府不得不考虑采取措施来应对这场由外国货币主导的金融动荡，以稳定国内经济和财政。

**完整事件代码**：
```pdx
flavor_tur.152 = { #The Red Coins
	type = country_event
	title = flavor_tur.152.title
	desc = flavor_tur.152.desc

	historical_info = flavor_tur.152.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1737.1.1
		monthly_chance = 15
	}

	trigger = {

		societal_value:mercantilism_vs_free_trade > -75

		OR = {
			AND = {
				stability < 80
				inflation > 0.1
			}
			AND = {
				stability < 80
				monthly_balance < 10
				gold < { value = monthly_income_trade_and_tax multiply = 10}
				num_loans > 0
			}
			AND = {
				stability < 80
				at_war = yes
				gold < { value = monthly_income_trade_and_tax multiply = 10}
			}
		}
	}

	option = {
		name = flavor_tur.152.a
		historical_option = yes

		add_inflation = inflation_severe_bonus

		change_gold_effect = { scale = 12 }

		add_stability = stability_mild_penalty

		change_societal_value = {
			type = mercantilism_vs_free_trade
			value = societal_value_huge_move_to_left
		}

		change_societal_value = {
			type = outward_vs_inward
			value = societal_value_minor_move_to_right
		}

		add_country_modifier = { modifier = foreign_coinage_ban years = 10 mode = add_and_extend }
	}

	option = {
		name = flavor_tur.152.b

		add_inflation = inflation_mild_penalty

		add_stability = stability_mild_bonus

		change_societal_value = {
			type = mercantilism_vs_free_trade
			value = societal_value_minor_move_to_right
		}
	}
}
```