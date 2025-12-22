## flavor_chi.111 朝堂党争与改革

**时间范围：** 1490.1.1 - 1600.1.1
**触发概率：** 每月 2% 概率

**触发条件：**
- 事件仅能触发一次。
- 仅限国家标签为 `CHI`（中国）的国家。
- 在触发时，会随机寻找一名行政能力（`adm`）大于等于90的人物，并将其保存为作用域目标（`target_character`）。

**关键效果：**
- **选项 A (flavor_chi.111.a):**
    - 增加少量威望（`prestige_weak_bonus`）。
    - 为国家添加名为 `chi_support_of_court_factions` 的修正，持续10年（替换模式）。

- **选项 B (flavor_chi.111.b):**
    - 为国家添加名为 `chi_judicial_reforms` 的修正，持续30年（替换模式）。
    - 增加农民阶层（`estate_type:peasants_estate`）的少量满意度（`estate_satisfaction_mild_bonus`）。

- **选项 C (flavor_chi.111.c):**
    - 将触发时找到的行政能力出众的目标人物（`target_character`）监禁5年。
    - 为国家添加名为 `chi_support_of_court_factions` 的修正，持续30年（替换模式）。
    - 增加大量政府点数（`government_power_extreme_bonus`）。

**背景介绍：**
此事件模拟了明朝中后期（约1490年至1600年间）朝堂上常见的政治斗争与改革尝试。这一时期，文官集团内部党争日趋激烈，宦官势力时起时落，而皇帝则需要在平衡各方势力、维持朝局稳定与推行必要的司法、行政改革之间做出抉择。事件中的选项反映了君主可能采取的不同策略：或偏袒支持某一派系以换取短期稳定，或推动触及既得利益的司法改革以图长治久安，亦或通过铁腕手段打击政敌来集中权力。

**完整事件代码：**
```plaintext
flavor_chi.111 = {
	type = country_event
	title = flavor_chi.111.title
	desc = flavor_chi.111.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1490.1.1
		to = 1600.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = exterior
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_character = {
			limit = {
				adm >= 90
			}
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_chi.111.a

		add_prestige = prestige_weak_bonus
		add_country_modifier = {
			mode = replace
			modifier = chi_support_of_court_factions
			years = 10
		}
	}

	option = {
		name = flavor_chi.111.b

		add_country_modifier = {
			mode = replace
			modifier = chi_judicial_reforms
			years = 30
		}
		add_estate_satisfaction = {
			type = estate_type:peasants_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_chi.111.c

		scope:target_character = {
			imprison_character_effect = {
				years = 5
			}
		}

		add_country_modifier = {
			mode = replace
			modifier = chi_support_of_court_factions
			years = 30
		}

		add_government_power = government_power_extreme_bonus
	}
}
```