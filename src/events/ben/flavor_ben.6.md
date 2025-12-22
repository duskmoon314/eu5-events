## [flavor_ben.6] 奴隶中心建设热潮

**时间范围**：1400.1.1 - 1821.1.1（每月 1% 概率）

**触发条件**：
- 国家总有效奴隶中心建筑等级大于等于20级。

**关键效果**：
- **选项 A**：
  - 设置变量 `ben_more_levels_of_slaves_building_flag`。
  - 显示自定义提示文本 `ben_slave_building_upgrade_tt`。

- **选项 B**：
  - 大幅改变社会价值观：`serfdom_vs_free_subjects` 向“右”移动（即加强农奴制或限制自由民的方向）。

**背景介绍**：
该事件模拟了贝宁（BEN）在1400年至1821年间，随着国内奴隶中心基础设施的大规模建设（总等级达到20级以上），社会内部可能出现的两种发展路径。一方面，统治者可能选择继续强化奴隶相关的建筑与制度；另一方面，也可能引发对社会结构（农奴制与自由民权利）的深刻调整，反映了该时期西非地区在奴隶贸易和本土社会制度间的复杂互动。

**完整事件代码**：
```pdx
flavor_ben.6 = {
	type = country_event
	title = flavor_ben.6.title
	desc = flavor_ben.6.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = BEN
		from = 1400.1.1
		to = 1821.1.1
		monthly_chance = 1
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	trigger = {
		total_effective_building_levels:slave_center >= 20	
	}

	option = {
		name = flavor_ben.6.a
		
		custom_tooltip = {
			text = ben_slave_building_upgrade_tt
			set_variable = ben_more_levels_of_slaves_building_flag
		}
	}

	option = {
		name = flavor_ben.6.b
		
		change_societal_value = {
			type = serfdom_vs_free_subjects
			value = societal_value_huge_move_to_right
		}
	}
}
```