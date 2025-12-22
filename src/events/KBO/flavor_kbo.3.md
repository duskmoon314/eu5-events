## [flavor_kbo.3] 宗教与社会的抉择

**时间范围**：1450.1.1 - 1550.1.1 （每月 5% 概率）

**触发条件**：
- 国家宗教为：逊尼派 (Sunni)
- 处于和平状态 (未处于战争中)

**关键效果**：
- **选项 A (flavor_kbo.3.a)**：**历史选项**
  - 社会价值观改变：`traditionalist_vs_innovative` 向“传统”方向大幅移动 (`societal_value_large_move_to_left`)
- **选项 B (flavor_kbo.3.b)**：
  - 增加少量稳定度 (`stability_mild_bonus`)

**背景介绍**：
在1450年至1550年间，作为逊尼派国家的统治者，在和平时期面临着内部社会发展的关键抉择。此事件反映了国家在稳定时期，是选择强化传统的社会结构与价值观以巩固统治基础，还是通过提升国家稳定来维持现状。插画描绘了神职人员阶层与贵族阶层之间的互动场景，暗示了决策可能涉及这两个重要阶层的力量平衡与国内政治。

**完整事件代码**：
```pdx
flavor_kbo.3 = {
	type = country_event
	title = flavor_kbo.3.title
	desc = flavor_kbo.3.desc
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = KBO
		from = 1450.1.1
		to = 1550.1.1
		monthly_chance = 5
	}	
	
	illustration_tags = {
        10 = angry
        10 = interior
    }	

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
	}

	trigger = {
		religion = religion:sunni
		at_war = no
	}

	option = {
		name = flavor_kbo.3.a
		historical_option = yes
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_left }
	}
	option = {
		name = flavor_kbo.3.b
		add_stability = stability_mild_bonus
	}
}
```