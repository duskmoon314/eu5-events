## [flavor_ser.41] 背后之刃

**时间范围**  
该事件为动态历史事件，无固定 `from` 和 `to` 日期限制。触发概率由游戏引擎根据条件动态计算，代码中未指定 `monthly_chance`。

**触发条件**  
事件代码中未直接定义 `trigger` 字段。触发条件需参考游戏内其他相关机制或事件链。

**关键效果**  
- **选项**：`flavor_ser.41.a`（无 `historical_option` 标记）
  - 效果：`add_prestige = prestige_mild_penalty`（增加轻度威望惩罚）

**背景介绍**  
此事件标题为“背后之刃”，描述了一场涉及贵族阶层的内部阴谋或背叛。事件插画标签暗示了场景发生在室内，并带有愤怒情绪。通过立即效果调用贵族阶层的前后景插画，强调了事件与贵族势力间的直接关联。玩家面临的选择将导致国家威望受到轻度损害，反映了此类内部动荡对统治者声誉的负面影响。

**完整事件代码**
```txt
flavor_ser.41 = { #A Dagger in the Back
	type = country_event
	title = flavor_ser.41.title
	desc = flavor_ser.41.desc

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_ser.41.a

		add_prestige = prestige_mild_penalty
	}
}
```