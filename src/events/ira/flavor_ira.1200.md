## [flavor_ira.1200] 什叶派崛起

**时间范围**：1337.1.1 - 1630.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家国教 **不是** 什叶派。
- 满足以下条件之一：
  - 任意拥有的省份中，主流宗教是什叶派。
  - 统治者本人的宗教是什叶派。

**关键效果**：
- **选项 A** (`flavor_ira.1200.a`)：
  - 将国家国教改为什叶派。
  - 将统治者及其家族成员的宗教改为什叶派。
  - 为国家添加名为 `ira_shia_conversion_policy` 的修正，持续时间为 `modifier_duration_years_normal`。
  - 在12至60个月后，静默触发事件 `flavor_ira.1201`。
  - 在12至60个月后，静默触发事件 `flavor_ira.1202`。
- **选项 B** (`flavor_ira.1200.b`)：
  - 为国家增加大量稳定度。

**背景介绍**：
此事件模拟了在14至17世纪期间，一个非什叶派国家内部什叶派势力兴起或统治者皈依什叶派所面临的抉择。国家可能面临来自内部什叶派省份或什叶派统治者的压力，需要决定是顺应潮流进行宗教改革，还是通过强化中央权威来维持现状。

**完整事件代码**：
```pdx
flavor_ira.1200 = {
	type = country_event
	title = flavor_ira.1200.title
	desc = flavor_ira.1200.desc

	dynamic_historical_event = {
		tag = IRA
		from = 1337.1.1
		to = 1630.1.1
		monthly_chance = 5
	}

	fire_only_once = yes

	trigger = {
		has_ruler = yes
		NOT = { religion = religion:shia }
		OR = {
			any_owned_location = { dominant_religion = religion:shia }
			ruler = { religion = religion:shia }
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler = { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_ira.1200.a
		change_religion = religion:shia
		change_religion_for_ruler_and_family = { country = ROOT religion = religion:shia }
		add_country_modifier = { modifier = ira_shia_conversion_policy years = modifier_duration_years_normal mode = add_and_extend }
		trigger_event_silently = { id = flavor_ira.1201  months = { 12 60 } }
		trigger_event_silently = { id = flavor_ira.1202  months = { 12 60 } }
	}
	option = {
		name = flavor_ira.1200.b
		add_stability = stability_extreme_bonus
	}
}
```