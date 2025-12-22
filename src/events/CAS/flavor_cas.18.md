## [flavor_cas.18] 佩德罗一世的继承

**时间范围**：1337.1.1 - 1400.1.1（每月 100% 概率）

**触发条件**：
- 政府类型为君主制 (`government_type = government_type:monarchy`)
- 当前统治者是人物 `cas_pedro_i_burgundy` (`ruler ?= { this = character:cas_pedro_i_burgundy }`)

**关键效果**：
- **选项 A** (`flavor_cas.18.a`)：
  - 使目标统治者（`target_ruler`）行为变得反复无常 (`set_character_erratic_behavior = yes`)
  - 国家合法性遭受轻度惩罚 (`add_legitimacy = legitimacy_mild_penalty`)

**背景介绍**：
该事件模拟了卡斯蒂利亚王国（CAS/SPA）在14世纪中后期，佩德罗一世（Pedro I）继承王位后可能引发的政治动荡。佩德罗一世（又称“残忍者”）的统治以与贵族阶层的激烈冲突和国内不稳定而闻名。此事件聚焦于其继位对国家合法性和统治者个人行为的影响，反映了中世纪伊比利亚半岛王权继承的典型危机。

**完整事件代码**：
```plaintext
flavor_cas.18 = { #The Succession of Pedro I
	type = country_event
	title = flavor_cas.18.title
	desc = flavor_cas.18.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 100
	}

	trigger = {
		government_type = government_type:monarchy
		ruler ?= {
			this = character:cas_pedro_i_burgundy
		}
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		#event_illustration_estate_background_effect = { background = estate_type:crown_estate }
		save_scope_as = target_country
		character:cas_alfonso_xi_burgundy = { save_scope_as = ruler_father }
		ruler ?= { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_cas.18.a
		scope:target_ruler = { set_character_erratic_behavior = yes }
		add_legitimacy = legitimacy_mild_penalty
	}
}
```