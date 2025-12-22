## [flavor_bra_dynasty.8] 维特尔斯巴赫家族的投资

**时间范围**：1300.1.1 - 1800.1.1（每月 100% 概率）

**触发条件**：
- 国家拥有统治者。
- 满足条件 `bra_has_dynastic_chaos_active_trigger = yes`（勃兰登堡王朝混乱状态激活）。
- 变量 `bra_wittelsbacher_investment_var` 的值大于等于 7。

**关键效果**：
- **选项 A**：
  - 移除国家修正 `bra_wittelsbacher_neglect`。
  - 移除变量 `bra_wittelsbacher_investment_var`。
  - 增加大量正统性（`legitimacy_severe_bonus`）。
  - 增加大量威望（`prestige_severe_bonus`）。
  - 增加大量稳定度（`stability_ultimate_bonus`）。

**背景介绍**：
在勃兰登堡漫长的历史中，维特尔斯巴赫家族曾一度有机会在该地区建立稳固的统治。当家族对勃兰登堡的投资达到一定程度，且当地正经历王朝混乱时，统治者可能面临一个关键抉择：是接受维特尔斯巴赫家族的深度介入，利用其资源巩固统治、恢复秩序，还是坚持原有的政治路线？此事件反映了中世纪至近代早期德意志地区诸侯国间复杂的王朝政治与权力博弈。

**完整事件代码**：
```plaintext
flavor_bra_dynasty.8 = {
	type = country_event
	title = flavor_bra_dynasty.8.title
	illustration_tags = {
		10 = exterior
		10 = armed
	}
	desc = flavor_bra_dynasty.8.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		from = 1300.1.1
		to = 1800.1.1
		monthly_chance = 100
	}
	trigger = {
		has_ruler = yes
		bra_has_dynastic_chaos_active_trigger = yes
		var:bra_wittelsbacher_investment_var >= 7
	}
	immediate = {
		ruler ?= {
			save_scope_as = target_character
		}
		set_variable = { name = bra_blocked_from_hohenzoller_event value = yes }
	}
	#Brandenburg shall become the pride of the Wittelsbacher
	option = {
		name = flavor_bra_dynasty.8.a
		remove_country_modifier = bra_wittelsbacher_neglect
		remove_variable = bra_wittelsbacher_investment_var
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_severe_bonus
		add_stability = stability_ultimate_bonus
	}
}
```