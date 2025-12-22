## [flavor_kni.1003] 骑士团内部事件

### 时间范围
*   **事件周期**：无明确 `from` 和 `to` 日期限制，为动态历史事件。
*   **触发概率**：无 `monthly_chance` 字段，触发依赖于游戏内条件。

### 触发条件
*   事件代码中未包含 `trigger` 字段，其触发条件由游戏引擎根据上下文动态决定。

### 关键效果
*   **选项 A**：
    *   **名称**：`flavor_kni.1003.a`
    *   **提示**：`flavor_kni.1003.a.t`（自定义提示文本）
    *   **历史选项**：未标记为历史选项 (`historical_option = yes`)。
    *   **具体效果**：选项代码块内未列出具体的修正项、数值变化或人物操作，其实际效果由游戏本地化文本和引擎逻辑定义。

### 背景介绍
此事件描述了条顿骑士团（或相关骑士团国家）内部发生的一次冲突或重要决策。从事件插画标签（愤怒、室内场景）和立即效果（聚焦于贵族阶层）来看，很可能涉及骑士团领导层与内部贵族阶层之间的权力斗争、政策分歧或利益分配问题，反映了中世纪军事修会内部治理的复杂性。

### 完整事件代码
```plaintext
flavor_kni.1003 = {
	type = country_event
	title = flavor_kni.1003.title
	desc = flavor_kni.1003.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kni.1003.a
		custom_tooltip = flavor_kni.1003.a.t
	}
}
```