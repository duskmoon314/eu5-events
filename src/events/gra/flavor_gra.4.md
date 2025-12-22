## [flavor_gra.4] 格拉纳达贵族事件

### 时间范围
- **起始日期**：未指定（`from` 字段缺失）
- **结束日期**：未指定（`to` 字段缺失）
- **触发概率**：未指定（`monthly_chance` 字段缺失）

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **触发条件**：代码中未明确指定 `trigger` 字段，因此无具体触发条件。

### 关键效果
- **选项名称**：`flavor_gra.4.a`
- **效果**：
  - 增加少量威望（`add_prestige = prestige_weak_bonus`）
- **历史选项**：未标注（无 `historical_option = yes`）

### 背景介绍
此事件涉及格拉纳达的贵族阶层。从事件插画标签（`angry`, `interior`）和立即效果中调用了贵族阶层（`estate_type:nobles_estate`）的插画来看，该事件可能与贵族内部的不满、宫廷内政或阶层关系有关。具体历史背景需结合游戏本地化文本（`title`, `desc`, `historical_info`）进一步解读。

### 完整事件代码
```plaintext
flavor_gra.4 = {
	type = country_event
	title = flavor_gra.4.title
	desc = flavor_gra.4.desc

	historical_info = flavor_gra.4.historical_info

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_gra.4.a

		add_prestige = prestige_weak_bonus
	}
}
```