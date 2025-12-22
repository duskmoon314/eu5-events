## [flavor_brapru.1805] 波兰强制摄政

### 时间范围
- **起始日期**：无明确限制（代码中未定义 `from` 和 `to` 字段）
- **触发概率**：无明确概率（代码中未定义 `monthly_chance` 字段）

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **具体条件**：代码中未定义 `trigger` 字段，触发条件需参考游戏内其他机制或事件链

### 关键效果
- **选项名称**：`flavor_brapru.1805.a`
- **效果**：
  - 显示自定义提示：`PRU_poland_enforced_regent`
  - 增加自由意愿：`+50`
  - 降低稳定度：`stability_mild_penalty`

### 背景介绍
此事件描述了普鲁士（或相关国家）面临波兰强制摄政的政治压力。贵族阶层（以插图中的贵族阶层为象征）对此表示强烈不满（插画标签包含“愤怒”情绪），导致国内自由意愿上升，同时国家稳定度受到轻微冲击。事件反映了18世纪中欧地区普鲁士与波兰之间复杂的政治干涉与主权斗争。

### 完整事件代码
```pdx
flavor_brapru.1805 = {
	type = country_event
	title = flavor_brapru.1805.title
	desc = flavor_brapru.1805.desc

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_brapru.1805.a

		custom_tooltip = PRU_poland_enforced_regent

		add_liberty_desire = 50

		add_stability = stability_mild_penalty
	}
}
```