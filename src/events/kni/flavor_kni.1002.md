## [flavor_kni.1002] 骑士团事件

**时间范围**  
事件代码中未定义 `from` 和 `to` 日期，也未定义 `monthly_chance` 概率。该事件可能通过特定条件触发，而非定期发生。

**触发条件**  
事件代码中未定义 `trigger` 字段。该事件可能由游戏引擎在特定情境下直接调用。

**关键效果**  
- **选项 A** (`flavor_kni.1002.a`)：
  - 显示自定义提示文本 (`custom_tooltip = flavor_kni.1002.a.t`)。
  - 代码中未标注 `historical_option = yes`，因此该选项不一定是历史选项。

**背景介绍**  
此事件与骑士团相关，从标题和描述键名推测，可能涉及骑士团内部事务、贵族阶层互动或特定决策。事件插画标签包含“愉快”和“户外”元素，且立即效果关联贵族阶层，暗示事件可能围绕贵族庄园或骑士团与贵族的关系展开。具体历史背景需结合游戏内本地化文本进一步确认。

**完整事件代码**
```txt
flavor_kni.1002 = {
	type = country_event
	title = flavor_kni.1002.title
	desc = flavor_kni.1002.desc

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kni.1002.a
		custom_tooltip = flavor_kni.1002.a.t
	}
}
```