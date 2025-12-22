## flavor_sco.1401 邓巴城堡（苏格兰）

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件通过其他机制（如 `monthly_chance` 或其他触发器）触发，但代码中未指定具体概率。

**触发条件**  
代码中未包含 `trigger` 字段，因此该事件可能通过游戏内其他脚本、特定日期或前置事件直接调用，而非基于常规条件（如控制地区、政府类型等）触发。

**关键效果**  
- **选项**：`flavor_sco.1401.a`  
  在省份 `dunbar` 添加地点修正 `sco_dunbar_castle`，持续时间为 `-1` 年（通常表示永久或直到被移除），模式为 `add_and_extend`（添加并延长现有修正）。

**背景介绍**  
邓巴城堡是苏格兰东海岸的一座重要中世纪堡垒，历史上曾多次在苏格兰独立战争和内部冲突中扮演关键角色。该事件可能反映了苏格兰王国对邓巴城堡的军事强化或象征性控制，以巩固其在边境地区的防御或权威。

**完整事件代码**
```txt
flavor_sco.1401 = { #Dunbar Castle (SCO)
	type = country_event
	title = flavor_sco.1401.title
	desc = flavor_sco.1401.desc

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}
	
	option = {
		name = flavor_sco.1401.a
		location:dunbar = {
			add_location_modifier = { modifier = sco_dunbar_castle years = -1 mode = add_and_extend }
		}
	}
}
```