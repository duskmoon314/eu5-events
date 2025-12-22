## [flavor_kni.2002] 骑士团内部事件

### 时间范围
此事件为动态历史事件，无固定的 `from` 和 `to` 日期限制。其触发概率由游戏引擎根据上下文动态计算，代码中未指定 `monthly_chance`。

### 触发条件
代码中未直接定义 `trigger` 字段，因此该事件的触发依赖于游戏引擎在其他地方（如事件链、特定条件）的调用。

### 关键效果
事件提供一个选项：
- **选项 A**：
  - 名称：`flavor_kni.2002.a`（本地化键）
  - 提示：附带自定义提示文本 `flavor_kni.2002.a.t`（本地化键）
  - 效果：代码中未列出具体效果（如修正项、数值变化等），实际效果由 `custom_tooltip` 所关联的游戏机制决定。

### 背景介绍
此事件涉及骑士团（Kni）的内部事务。从事件标签（`happy`, `interior`）和立即效果中调用贵族阶层（`nobles_estate`）的插图来看，该事件可能描绘了骑士团领导层或贵族阶层内部一次积极的会面或决策场景，反映了其统治集团内部的动态。

### 完整事件代码
```txt
flavor_kni.2002 = {
	type = country_event
	title = flavor_kni.2002.title
	desc = flavor_kni.2002.desc

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kni.2002.a
		custom_tooltip = flavor_kni.2002.a.t
	}
}
```