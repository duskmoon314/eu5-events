## [flavor_gra.2] 格拉纳达控制西西里

**时间范围**  
事件每月有 5% 概率触发，无固定起止日期（动态历史事件）。

**触发条件**  
- 国家标签为 `GRA`（格拉纳达）
- 完全拥有地区 `sicily_area`（西西里地区）

**关键效果**  
- **选项**：`flavor_gra.2.a`  
  - 为国家添加名为 `sicily_in_safe_hands` 的修正，持续 10 年（若已有该修正则延长持续时间）

**背景介绍**  
该事件模拟了格拉纳达王国在完全控制西西里地区后，巩固其统治并确保该地区稳定的情景。事件通过给予长期的国家修正，反映了格拉纳达对西西里地区的有效治理与安全保障。

**完整事件代码**  
```plaintext
flavor_gra.2 = {
	type = country_event
	title = flavor_gra.2.title
	desc = flavor_gra.2.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = GRA
		monthly_chance = 5
	}
	
	trigger = {
		own_entire_area = area:sicily_area
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
		
	option = {
		name = flavor_gra.2.a
		add_country_modifier = { modifier = sicily_in_safe_hands years = 10 mode = add_and_extend }  
	}
}
```