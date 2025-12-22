## flavor_tur.108 大贬值

**时间范围**：1537.1.1 - 1637.1.1（每月 15% 概率触发）

**触发条件**：
- 国家内存在超过4个市场。
- 满足以下任一条件组合：
  1. 稳定度低于60，**且** 国库黄金少于（月度贸易与税收收入的10倍）。
  2. 稳定度低于80，**且** 月度财政余额低于10，**且** 国库黄金少于（月度贸易与税收收入的10倍），**且** 拥有至少1笔贷款。
  3. 稳定度低于80，**且** 处于战争状态，**且** 国库黄金少于（月度贸易与税收收入的10倍）。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加极端惩罚级别的通货膨胀。
  - 黄金数量乘以5倍。
  - 增加轻微奖励级别的稳定度。
  - 社会价值观“资本经济与传统经济”大幅向左移动。
- **选项 B**：
  - 社会价值观“资本经济与传统经济”轻微向右移动。
  - 增加微弱惩罚级别的稳定度。

**背景介绍**：
该事件模拟了奥斯曼帝国在16至17世纪面临财政危机时可能采取的“大贬值”政策。由于连年战争、行政开支庞大或经济管理不善，帝国国库空虚、负债累累。统治者面临两难选择：通过大幅降低货币含金量来迅速获取短期资金（选项A，历史路径），但这会引发严重通货膨胀和经济动荡；或者拒绝贬值，试图通过其他方式维持货币信用（选项B），但这可能无法解决迫在眉睫的财政危机并导致政局不稳。这一决策深刻影响了帝国的经济结构和社会价值观取向。

**完整事件代码**：
```txt
flavor_tur.108 = { #The Great Debasement
	type = country_event
	title = flavor_tur.108.title
	desc = flavor_tur.108.desc

	historical_info = flavor_tur.108.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1637.1.1
		monthly_chance = 15
	}

	trigger = {

		any_market_present_in_country = { count > 4 }

		OR = {
			AND = {
				stability < 60
				gold < { value = monthly_income_trade_and_tax multiply = 10}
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
		name = flavor_tur.108.a
		historical_option = yes

		add_inflation = inflation_extreme_penalty

		change_gold_effect = { scale = 5 }

		add_stability = stability_mild_bonus

		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_large_move_to_left
		}
	}

	option = {
		name = flavor_tur.108.b

		change_societal_value = {
			type = capital_economy_vs_traditional_economy
			value = societal_value_minor_move_to_right
		}

		add_stability = stability_weak_penalty
	}
}
```