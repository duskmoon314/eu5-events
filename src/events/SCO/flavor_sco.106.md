## flavor_sco.106 斯图亚特家族登基

**时间范围**：1362.1.1 - 1399.1.1（每月 20% 概率）

**触发条件**：
- 国家拥有统治者。
- 当前统治者**不**拥有变量 `designated_stewart_heir`。
- 当前统治者**不**拥有变量 `sco_stewart_heir`。
- 国家处于和平状态（未处于战争）。
- 国家拥有变量 `sco_went_stewarts_route`。
- 角色 `sco_robert_ii` 存活。

**关键效果**：
- **选项：斯图亚特家族现在将成为苏格兰的统治者**
  - 将统治者设置为 `sco_robert_ii`。
  - 增加少量稳定度。
  - 增加少量正统性。

**背景介绍**：
该事件模拟了苏格兰历史上斯图亚特家族获得王位的关键时刻。在14世纪后期，苏格兰王位继承面临不确定性。当特定的政治路线（`sco_went_stewarts_route`）被选择，且满足和平、无指定继承人等条件时，罗伯特二世（Robert II）作为斯图亚特家族的代表，将登上王位，开启斯图亚特王朝在苏格兰的统治。

**完整事件代码**：
```pdx
flavor_sco.106 = { # Ascension of the Stewarts
	type = country_event
	fire_only_once = yes
 	title = flavor_sco.106.title
 	desc = flavor_sco.106.desc

	dynamic_historical_event = {
		tag = SCO
		from = 1362.1.1
		to = 1399.1.1
		monthly_chance = 20
	}

 	trigger = {
		has_ruler = yes
		ruler = {
			NOT = { has_variable = designated_stewart_heir }
			NOT = { has_variable = sco_stewart_heir }
		}
		at_war = no
		has_variable = sco_went_stewarts_route
		character:sco_robert_ii ?= {
			is_alive = yes
		}
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		previous_ruler ?= {
			save_scope_as = sco_old_ruler
		}
		character:sco_robert_ii ?= {
			save_scope_as = target_character
		}
	}

 	option = { # The Stewarts will now preside as rulers of Scotland
		name = flavor_sco.106.a
		set_new_ruler = scope:target_character
		add_stability = stability_mild_bonus
		add_legitimacy = legitimacy_mild_bonus
 	}

	after = {
		previous_ruler ?= {
			remove_variable = designated_stewart_heir
		}
		character:sco_robert_ii ?= {
			remove_variable = sco_stewart_heir
		}
		remove_variable = sco_went_stewarts_route
	}
}
```