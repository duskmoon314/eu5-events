## flavor_swe.12 瑞典重商主义政策

### 时间范围
- **起始日期**：1620.1.1
- **结束日期**：1640.1.1
- **触发概率**：每月 2% 概率

### 触发条件
- **国家**：必须为瑞典（`tag = SWE`）
- **事件类型**：动态历史事件，仅触发一次（`fire_only_once = yes`）

### 关键效果
- **选项 A**：`flavor_swe.12.a`
  - 将社会价值观“重商主义 vs 自由贸易”向左移动（即偏向重商主义）
- **选项 B**：`flavor_swe.12.b`
  - 将社会价值观“重商主义 vs 自由贸易”向右移动（即偏向自由贸易）

### 背景介绍
该事件反映了17世纪上半叶瑞典王国在波罗的海霸权扩张时期面临的经济政策抉择。随着三十年战争的进行和领土扩张，瑞典需要决定其贸易政策方向：是继续推行国家主导、保护国内产业的重商主义政策，还是逐步转向更开放的自由贸易体系，以适应不断增长的海外贸易需求和新兴商业阶层的利益。

### 完整事件代码
```plaintext
flavor_swe.12 = {
	type = country_event
	title = flavor_swe.12.title
	desc = flavor_swe.12.desc
	historical_info = flavor_swe.12.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1620.1.1
		to = 1640.1.1
		monthly_chance = 2
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}
	
	option = {
		name = flavor_swe.12.a
		change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_left }
	}
	option = {
		name = flavor_swe.12.b
		change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_move_to_right }
	}
}
```