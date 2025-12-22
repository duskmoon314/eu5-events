## flavor_vij.1003 维贾亚纳加尔宫廷景象

**时间范围**：无明确起止日期（代码中未定义 `from` 和 `to` 字段）
**触发概率**：无明确概率（代码中未定义 `monthly_chance` 字段）

**触发条件**：无明确触发条件（代码中未定义 `trigger` 字段）

**关键效果**：
- **选项 A**（`flavor_vij.1003.a`）：
  - 增加少量威望（`add_prestige = prestige_mild_bonus`）

**背景介绍**：
此事件描绘了维贾亚纳加尔帝国宫廷内部的一个场景，展现了贵族与士兵阶层之间的互动。事件插图被标记为“欢快”与“室内”，暗示这可能是一次宫廷集会、庆典或军事检阅。选择接受此场景会为统治者带来一定的声望提升，反映了此类公开活动对巩固权威的积极作用。

**完整事件代码**：
```txt
flavor_vij.1003 = {
	type = country_event
	title = flavor_vij.1003.title
	desc = flavor_vij.1003.desc

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:nobles background = pop_type:soldiers }
	}

	option = {
		name = flavor_vij.1003.a
		add_prestige = prestige_mild_bonus
	}
}
```