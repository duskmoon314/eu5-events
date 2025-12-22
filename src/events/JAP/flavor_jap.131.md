## 131 半税令

**时间范围**：1368.1.1 - 1405.1.1（每月 9% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家未处于战争状态。

**关键效果**：
- **选项 A：颁布法令！**
  - 标记为历史选项。
  - 获得大量金钱。
  - 添加国家修正 `jap_half_tax_decree`，持续 20 年。
- **选项 B：允许部分没收皇室土地**
  - 稳定度小幅下降。
  - 正统性小幅下降。
  - 获得巨额金钱。
  - 添加国家修正 `jap_half_tax_decree_dishonor`，持续 20 年。

**背景介绍**：
在室町幕府早期，为了应对财政压力、安抚武士阶层或处理皇室与幕府之间的土地与税收关系，幕府将军可能考虑颁布一项名为“半税令”的法令。该法令旨在通过调整税收政策来增加收入或巩固统治，其具体执行方式（是直接颁布还是通过没收部分皇室土地来达成目标）将带来不同的政治与经济后果。

**完整事件代码**：
```pdx
flavor_jap.131 = { # Half-Tax Decree
	type = country_event
	title = flavor_jap.131.title
	desc = flavor_jap.131.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1368.1.1
		to = 1405.1.1
		monthly_chance = 9
	}

	trigger = {
		has_ruler = yes
		at_war = no
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
	}

	option = { # Issue the Decree!
		name = flavor_jap.131.a
		historical_option = yes
		change_gold_effect = { scale = 6 }
		add_country_modifier = { modifier = jap_half_tax_decree years = 20 mode = add }
	}

	option = { # Allow some confiscation of Imperial lands
		name = flavor_jap.131.b
		add_stability = stability_mild_penalty
		add_legitimacy = legitimacy_mild_penalty
		change_gold_effect = { scale = 9 }
		add_country_modifier = { modifier = jap_half_tax_decree_dishonor years = 20 mode = add }
	}
}
```