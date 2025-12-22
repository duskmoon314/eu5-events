## [flavor_mam.16] 马穆鲁克贸易争端

**时间范围**  
无明确时间范围（代码中未定义 `from` 和 `to` 字段）

**触发概率**  
无明确触发概率（代码中未定义 `monthly_chance` 字段）

**触发条件**  
无明确触发条件（代码中未定义 `trigger` 字段）

**关键效果**  
- **选项 A**（名称：flavor_mam.16.a）
  - 对目标国家 `c:MAM` 添加宣战理由：`casus_belli:cb_trade_war_triggered`（贸易战争）

**背景介绍**  
该事件反映了马穆鲁克苏丹国（MAM）内部或与其贸易伙伴之间可能爆发的贸易争端。事件描述（flavor_mam.16.desc）和标题（flavor_mam.16.title）暗示了紧张局势的升级，最终可能引发一场由贸易冲突导致的战争。插图标签（interior, regular）和立即效果中设置的士兵人口类型插图，进一步烘托了内部军事动员或紧张对峙的氛围。

**完整事件代码**
```txt
flavor_mam.16 = {
	type = country_event
	title = flavor_mam.16.title
	desc = flavor_mam.16.desc

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}

	option = {
		name = flavor_mam.16.a
		add_casus_belli = {	target = c:MAM	type = casus_belli:cb_trade_war_triggered	}
	}
}
```