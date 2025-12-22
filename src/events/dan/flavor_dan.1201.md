## flavor_dan.1201 婚姻被接受

**时间范围**  
无明确 `from` 和 `to` 日期限制，无 `monthly_chance` 概率设定。

**触发条件**  
事件代码中未包含 `trigger` 字段，具体触发条件需参考游戏内其他相关事件或机制。

**关键效果**  
- **选项**：`flavor_dan.1201.a`
  - 效果：显示为工具提示，执行操作 `scope:target_valdemar` 与 `scope:target_helvig` 结婚（`marry_character`）。

**背景介绍**  
该事件涉及两位人物——瓦尔德马（Valdemar）与赫尔维格（Helvig）的婚姻被接受。在游戏中，这通常代表一次重要的政治联姻或贵族结合，可能旨在巩固联盟、加强家族纽带或提升统治合法性。此类事件常见于中世纪至近代早期欧洲的王室与贵族互动中，婚姻往往是外交与权力博弈的关键工具。

**完整事件代码**
```txt
flavor_dan.1201 = { #Marriage Accepted
	type = country_event
	title = flavor_dan.1200.title
	desc = flavor_dan.1201.desc

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_dan.1201.a
		show_as_tooltip = { scope:target_valdemar = { marry_character = scope:target_helvig } }
	}
}
```