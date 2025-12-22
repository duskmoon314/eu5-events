## flavor_lit.34 立陶宛整合鲁塞尼亚法律

**时间范围**：1350.1.1 - 1450.1.1，每月 3% 概率触发

**触发条件**：
- 国家在 `ruthenia_region`（鲁塞尼亚地区）拥有存在度。

**关键效果**：
- **选项 A**：
    - 解锁一项名为 `lit_integrated_ruthenian_laws`（立陶宛整合的鲁塞尼亚法律）的阶层特权。
- **选项 B**：
    - 获得 `stability_mild_bonus`（少量稳定性提升）。
    - 一个自定义提示效果：国家所有省份中，与主流文化相同的所有人口获得 `pop_satisfaction_mild_bonus`（少量人口满意度提升）。

**背景介绍**：
该事件反映了14至15世纪立陶宛大公国向东扩张，兼并了大量鲁塞尼亚（今白俄罗斯、乌克兰等地）领土后所面临的管理挑战。如何对待这些新领土上信仰东正教、拥有不同法律传统的斯拉夫人口，成为立陶宛统治者需要做出的关键决策。是选择整合当地法律传统以稳固统治，还是强化立陶宛本土贵族的主导地位，将决定国家未来的内部凝聚力与治理模式。

**完整事件代码**：
```plaintext
flavor_lit.34 = {
	type = country_event
	title = flavor_lit.34.title
	desc = flavor_lit.34.desc

	dynamic_historical_event = {
		tag = LIT
		from = 1350.1.1
		to = 1450.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_lit.34.a

		unlock_estate_privilege_effect = {
			type = lit_integrated_ruthenian_laws
		}
	}

	trigger = {
		has_presence_in = region:ruthenia_region
	}

	option = {
		name = flavor_lit.34.b

		add_stability = stability_mild_bonus

		custom_tooltip = {
			text = lit_all_lithuanian_nobles_gain_pop_satisfaction_tt
			every_owned_location = {
				every_pop = {
					limit = {
						culture = root.culture
					}
					add_pop_satisfaction = pop_satisfaction_mild_bonus
				}
			}
		}
	}
}
```