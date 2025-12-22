## flavor_pap.18 圣物崇拜的争议

**时间范围**：1437.1.1 - 1537.1.1，每月 5% 概率触发

**触发条件**：
- 天主教改革意愿大于等于25%。
- 路德宗尚未被启用。

**关键效果**：
- **选项 A** (flavor_pap.18.a)：
  - 稳定性大幅下降。
  - 天主教改革意愿大幅降低。
  - 政府点数大幅增加。
  - 在天主教会国际组织中添加“禁止圣物崇拜”政策。
- **选项 B** (flavor_pap.18.b)：
  - 政府点数大幅减少。
  - 天主教改革意愿轻微增加。
- **选项 C** (flavor_pap.18.c)：
  - 稳定性轻微下降。
  - 天主教改革意愿轻微降低。
  - 在天主教会国际组织中添加“限制圣物崇拜”政策。

**背景介绍**：
在宗教改革前夕，天主教会内部对圣物崇拜的实践产生了激烈争论。一方面，圣物崇拜是教会重要的传统和收入来源，也是信徒虔诚的体现；另一方面，过度的商业化与迷信色彩引发了部分改革派神学家的批评，他们认为这偏离了信仰的核心。教廷必须对此做出回应，其决定将影响教会的改革意愿、内部稳定以及对世俗权力的掌控。

**完整事件代码**：
```plaintext
flavor_pap.18 = {
	type = country_event
	fire_only_once = yes
	title = flavor_pap.18.title
	desc = flavor_pap.18.desc

	dynamic_historical_event = {
		tag = PAP
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}
	
	trigger = {
		religion:catholic = { reform_desire >= 0.25 }
		NOT = { religion:lutheran = { is_religion_enabled = yes} }
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	
	option = {
		name = flavor_pap.18.a
		add_stability = stability_extreme_penalty
		religion:catholic = { add_reform_desire = reform_desire_severe_decrease }
		add_government_power = government_power_extreme_bonus
		custom_tooltip = disables_veneration_of_relics

		international_organization:catholic_church = {
			add_policy_to_international_organization = policy:no_veneration
		}
	}
	
	option = {
		name = flavor_pap.18.b

		add_government_power = government_power_extreme_penalty
		religion:catholic = { add_reform_desire = reform_desire_weak_increase }
	}

	option = {
		name = flavor_pap.18.c

		add_stability = stability_weak_penalty
		religion:catholic = { add_reform_desire = reform_desire_weak_decrease }
		international_organization:catholic_church = {
			add_policy_to_international_organization = policy:limited_veneration
		}
	}
}
```