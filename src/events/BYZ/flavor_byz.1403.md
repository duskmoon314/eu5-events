## flavor_byz.1403 拜占庭的回应 - 消极

**时间范围**  
该事件没有指定 `from` 和 `to` 日期，也没有 `monthly_chance` 概率设置，表明它是一个由特定条件触发的事件，而非周期性事件。

**触发条件**  
事件代码中未包含 `trigger` 字段，因此其触发条件依赖于外部脚本或前置事件。

**关键效果**  
- **选项 A** (`flavor_byz.1403.a`)：
  - 显示自定义提示 `BYZ_DEAL_REJECTED`（交易被拒绝）。
  - 此选项没有标注 `historical_option = yes`，因此不是强制性的历史选项。

**背景介绍**  
此事件描述了拜占庭帝国（或其继承者）对某一外部提议或交易采取了消极或拒绝的立场。事件插画标签（愤怒、外部场景）和贵族阶层的前后景效果，暗示这可能涉及与国内贵族利益相关的重大外交或内部决策，其拒绝可能导致贵族阶层的不满或政治紧张。

**完整事件代码**
```txt
flavor_byz.1403 = { #Response for Byz - Negative
	type = country_event
	title = flavor_byz.1403.title
	desc = flavor_byz.1403.desc

	illustration_tags = {
		10 = exterior
		10 = angry
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_byz.1403.a

		custom_tooltip = BYZ_DEAL_REJECTED
	}
}
```