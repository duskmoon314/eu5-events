## flavor_swe.32 事件名（基于标题占位符推测为“瑞典相关风味事件”）

**时间范围**：1737年1月1日 - 1778年1月1日，每月 1% 概率触发

**触发条件**：
- 事件仅对标签为 `SWE`（瑞典）的国家有效。
- 事件在指定时间范围内（1737.1.1至1778.1.1）每月有1%概率触发。
- 事件仅能触发一次（`fire_only_once = yes`）。

**关键效果**：
- **选项 A**（名称占位符：`flavor_swe.32.a`）：
  - 增加 `prestige_mild_bonus`（轻度威望加成）。
  - 增加 `research_progress_severe_bonus`（显著研究进度加成）。

**背景介绍**：
此事件是瑞典（SWE）在18世纪中后期（1737年至1778年间）可能经历的一个动态历史事件。从事件效果来看，它可能反映了瑞典在该时期于科技、文化或军事领域取得的一次重要进展或成就，从而为国家带来了威望的提升和科研的加速。事件与贵族阶层（`nobles_estate`）的插画关联，暗示其可能与国内贵族势力的支持或某种制度改革有关。

**完整事件代码**：
```plaintext
flavor_swe.32 = {
	type = country_event
	title = flavor_swe.32.title
	desc = flavor_swe.32.desc
	historical_info = flavor_swe.32.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1737.1.1
		to = 1778.1.1
		monthly_chance = 1
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_swe.32.a
		add_prestige = prestige_mild_bonus
		add_research_progress = research_progress_severe_bonus
	}
}
```