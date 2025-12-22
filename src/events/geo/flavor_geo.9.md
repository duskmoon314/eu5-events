## [flavor_geo.9] 东方的基督教

### 时间范围
- 事件未指定 `from` 和 `to` 日期，因此无固定时间范围。
- 事件未指定 `monthly_chance`，因此无固定月度触发概率。

### 触发条件
- 事件代码中未定义 `trigger` 字段，具体触发条件需参考游戏内其他机制或事件链。

### 关键效果
- **选项 A (flavor_geo.9.a)**:
  - 减少 5 金币。
  - 为格鲁吉亚 (GEO) 设置变量 `received_money_variable`。
- **选项 B (flavor_geo.9.b)**:
  - 显示自定义提示文本 "up_to_x_commoners_will_migrate_tt"（暗示部分平民将迁移）。
- **选项 C (flavor_geo.9.c)**:
  - 为格鲁吉亚 (GEO) 设置变量 `received_nothing_variable`。

### 背景介绍
该事件聚焦于格鲁吉亚地区的基督教发展。作为高加索地区的重要基督教国家，格鲁吉亚在历史上长期处于东西方文明的交汇点，其宗教、文化与政治深受拜占庭及周边伊斯兰势力的影响。事件可能涉及教会事务、资源分配或人口流动，反映了该地区在宗教与世俗权力互动中的独特处境。

### 完整事件代码
```plaintext
flavor_geo.9 = { #[ShowReligionGroupNameWithNoTooltip('christian')] in the East
	type = country_event
	title = flavor_geo.9.title
	desc = flavor_geo.9.desc

	illustration_tags = {
		10 = interior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_geo.9.a

		change_gold_effect = { scale = -5 }
		c:GEO = {
			set_variable = received_money_variable
		}
	}
	option = {
		name = flavor_geo.9.b

		custom_tooltip = up_to_x_commoners_will_migrate_tt
	}

	option = {
		name = flavor_geo.9.c

		c:GEO = {
			set_variable = received_nothing_variable
		}
	}

	after = {
		c:GEO = {
			trigger_event_non_silently = {
				id = flavor_geo.10
				months = { 3 4 }
			}
		}
	}
}
```