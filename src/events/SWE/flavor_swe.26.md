## flavor_swe.26 瑞典贵族改革

**时间范围**：1795.1.1 - 1800.1.1（每月 5% 概率）

**触发条件**：
- 仅限国家标签为 `SWE`（瑞典）的国家。
- 事件仅能触发一次。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加农民阶层、市民阶层、教士阶层的满意度（`estate_satisfaction_mild_bonus`）。
  - 大幅降低贵族阶层的满意度（`estate_satisfaction_extreme_penalty`）。
- **选项 B**：
  - 增加贵族阶层的满意度（`estate_satisfaction_mild_bonus`）。
  - 大幅降低正统性（`legitimacy_severe_penalty`）。

**背景介绍**：
此事件模拟了18世纪末瑞典面临的社会改革压力。在法国大革命思潮的影响下，瑞典国内要求限制传统贵族特权、提升其他社会阶层地位的呼声日益高涨。国王古斯塔夫四世·阿道夫在位期间，瑞典社会正处于传统等级制度与近代平等观念冲突的关键时期，王室需要在维护贵族支持与顺应改革潮流之间做出艰难抉择。

**完整事件代码**：
```plaintext
flavor_swe.26 = {
	type = country_event
	title = flavor_swe.26.title
	desc = flavor_swe.26.desc
	historical_info = flavor_swe.26.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1795.1.1
		to = 1800.1.1
		monthly_chance = 5
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_swe.26.a
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }
	}
	option = {
		name = flavor_swe.26.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_legitimacy = legitimacy_severe_penalty
	}
}
```