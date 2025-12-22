## flavor_boh.16 胡斯派势力壮大

**时间范围**：无明确起止日期（代码中未定义 `from` 和 `to` 字段）
**触发概率**：无明确概率（代码中未定义 `monthly_chance` 字段）
**触发条件**：无明确条件（代码中未定义 `trigger` 字段）

**关键效果**：
- **选项 A**：`flavor_boh.16.a`
  - 显示自定义提示文本 `lots_of_hussites_tt`
  - 设置标志 `lots_of_hussites = yes`

**背景介绍**：
该事件描述了波希米亚地区胡斯派（Hussites）宗教势力的显著增长或影响力扩大。胡斯派是15世纪起源于波希米亚的基督教改革运动，以扬·胡斯（Jan Hus）的教义为基础，曾引发长期的胡斯战争。此事件可能反映了胡斯派在波希米亚社会、政治或宗教结构中占据重要地位的时刻，通常与宗教冲突、国家稳定或内部派系斗争相关。

**完整事件代码**：
```plaintext
flavor_boh.16 = {
	type = country_event
	title = flavor_boh.16.title
	desc = flavor_boh.16.desc

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_boh.16.a
		custom_tooltip = {
			text = lots_of_hussites_tt
			lots_of_hussites = yes
		}
	}
}
```