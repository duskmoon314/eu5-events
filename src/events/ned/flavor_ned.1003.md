## flavor_ned.1003 增加对不列颠的控制

**时间范围**  
该事件为一次性事件（`fire_only_once = yes`），无具体起止日期。

**触发条件**  
- 事件为一次性国家事件。
- 事件触发时，会保存当前统治者或摄政为 `target_character`。

**关键效果**  
- **选项 A**：解锁议会议题“增加对不列颠的控制”（`unlock_parliament_issue_effect = { type = increase_control_in_britain }`）。

**背景介绍**  
该事件反映了尼德兰（或相关国家）在特定历史时期，为扩大在不列颠地区的影响力或控制力，通过议会机制提出并推动相关议题的政治决策过程。事件通常与尼德兰的对外扩张、贸易竞争或外交策略有关。

**完整事件代码**
```txt
flavor_ned.1003 = {
	hide_portraits = yes
	type = country_event

	title = flavor_ned.1003.title
	desc = flavor_ned.1003.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ned.1003.a

		unlock_parliament_issue_effect = { type = increase_control_in_britain }
	}
}
```