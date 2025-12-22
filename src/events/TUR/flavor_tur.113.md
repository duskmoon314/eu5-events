## flavor_tur.113 君王谏言

**时间范围**：1537.1.1 - 1837.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有君主。
- 满足以下任一条件：
  1. 稳定度 < 60。
  2. 通货膨胀 > 0.05。
  3. 同时满足：
     - 稳定度 < 80。
     - 月度收支 < 10。
     - 国库资金 < (月度贸易与税收收入 × 10)。
     - 贷款数量 > 0。
  4. 同时满足：
     - 稳定度 < 80。
     - 处于战争状态。
     - 国库资金 < (月度贸易与税收收入 × 10)。

**关键效果**：
- **选项 A (flavor_tur.113.a)**：
  - 使当前君主获得 2 点行政、外交和军事能力。

- **选项 B (flavor_tur.113.b)**：
  - **触发条件**：政府点数 < 80。
  - 增加少量政府点数。

- **选项 C (flavor_tur.113.c)**：
  - 增加少量威望。
  - 稳定度轻微下降。
  - 社会价值观“农奴制 vs 自由民”轻微向左（偏向自由民）移动。
  - 显示自定义提示文本 `executed_authors.tt`。

**背景介绍**：
此事件模拟了奥斯曼帝国（TUR）在1537年至1837年间，当国家面临内部不稳定、经济困难或战争压力时，君主可能收到来自顾问或智者的治国谏言。这些建议旨在帮助统治者提升个人能力、巩固政府权威或通过社会改革来应对危机，反映了帝国在漫长统治中应对治理挑战的典型情境。

**完整事件代码**：
```pdx
flavor_tur.113 = { #Advice for Kings
	type = country_event
	title = flavor_tur.113.title
	desc = flavor_tur.113.desc

	historical_info = flavor_tur.113.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_ruler = yes

		OR = {
			stability < 60
			inflation > 0.05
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

	immediate = {

		root.ruler = { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_tur.113.a

		scope:target_ruler = {
			add_adm = 2
			add_dip = 2
			add_mil = 2
		}
	}

	option = {
		name = flavor_tur.113.b

		trigger = {
			government_power < 80
		}

		add_government_power = government_power_mild_bonus
	}

	option = {
		name = flavor_tur.113.c

		custom_tooltip = executed_authors.tt

		add_prestige = prestige_mild_bonus

		add_stability = stability_weak_penalty

		change_societal_value = {
  			type = serfdom_vs_free_subjects
 			value = societal_value_minor_move_to_left
  		}
	}
}
```