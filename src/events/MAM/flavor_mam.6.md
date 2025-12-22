## [flavor_mam.6] 马穆鲁克贵族与市民阶层互动

**时间范围**  
该事件为动态历史事件，无具体 `from` 和 `to` 日期限制。触发概率未在代码中指定 `monthly_chance` 字段。

**触发条件**  
代码中未定义 `trigger` 字段，因此该事件可能通过其他游戏机制（如特定决策、任务或脚本）触发，或为无条件触发的事件。

**关键效果**  
- **选项 A (flavor_mam.6.a)**：
  - 获得金钱：`change_gold_effect = { scale = 3 }`（根据游戏内经济规模获得一定数量的金钱）
  - 增加威望：`add_prestige = prestige_weak_bonus`（获得少量威望加成）

**背景介绍**  
此事件描述了马穆鲁克苏丹国（Mamluk Sultanate）内部贵族（Nobles）与市民（Burghers）阶层之间的一次典型互动。在15-16世纪，马穆鲁克政权依赖于军事贵族（马穆鲁克）和城市商人、行会的支持来维持统治与财政收入。此类事件可能反映了苏丹通过调解或利用两个阶层的关系，来巩固自身权威并获取经济资源。

**完整事件代码**
```eu5
flavor_mam.6 = { 
	type = country_event
	title = flavor_mam.6.title
	desc = flavor_mam.6.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_mam.6.a
		change_gold_effect = { scale = 3 }
		add_prestige = prestige_weak_bonus
	}
}
```