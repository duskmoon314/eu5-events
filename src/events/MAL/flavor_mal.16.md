## [flavor_mal.16] 贵族支持

### 时间范围
- **事件窗口期**：无明确 `from` 和 `to` 日期限制（全局可触发）。
- **触发概率**：无 `monthly_chance` 字段，为条件满足时即时触发。

### 触发条件
- **国家类型**：必须为 `MAL`（推测为马拉维或特定国家标签）。
- **其他条件**：代码中未显示 `trigger` 字段，具体触发条件需参考游戏内其他机制或事件链。

### 关键效果
- **选项 A**：`flavor_mal.16.a`
  - 增加 `stability_mild_bonus`（少量稳定度）。
  - 增加 `government_power_mild_bonus`（少量政府力量）。
  - **历史选项**：未标记 `historical_option = yes`。

### 背景介绍
此事件描述了马拉维（或特定国家）的贵族阶层对统治者表达了支持。作为回报，统治者获得了贵族们提供的资源与政治背书，这有助于巩固国内稳定并增强政府的行政能力。事件反映了前现代社会中，君主与地方精英之间相互依存、互惠互利的关系。

### 完整事件代码
```pdx
flavor_mal.16 = {
	type = country_event
	title = flavor_mal.16.title
	desc = flavor_mal.16.desc

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:JOL = { save_scope_as = target_country }
	}
	#Good
	option = {
		name = flavor_mal.16.a

		add_stability = stability_mild_bonus
		add_government_power = government_power_mild_bonus
	}
}
```