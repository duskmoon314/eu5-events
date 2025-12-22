## flavor_ser.180 修订《扎科诺普拉维洛》

**时间范围**  
1350.1.1 - 1836.1.1（每月 10% 概率）

**触发条件**  
- 宗教影响力 ≥ 50

**关键效果**  
- **选项 A**（`flavor_ser.180.a`）  
  - 增加教士阶层满意度：轻微惩罚  
  - 改变社会价值观：传统主义 vs 创新 → 向右移动（趋向传统主义）

- **选项 B**（`flavor_ser.180.b`）  
  - 增加教士阶层满意度：轻微奖励  
  - 改变社会价值观：传统主义 vs 创新 → 向左移动（趋向创新）

**背景介绍**  
《扎科诺普拉维洛》是塞尔维亚中世纪的重要法典，融合了教会法规与世俗法律。随着时代变迁，法典需要修订以适应新的政治与宗教环境。此事件反映了塞尔维亚统治者如何平衡传统宗教权威与社会改革需求，修订法典的过程将直接影响教士阶层的态度与国家的发展方向。

**完整事件代码**  
```pdx
flavor_ser.180 = { # Revising the Zakonopravilo
	type = country_event
	title = flavor_ser.180.title
	desc = flavor_ser.180.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SER
		from = 1350.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	trigger = {
		religious_influence >= 50
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_ser.180.a
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}
	}

	option = {
		name = flavor_ser.180.b
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
	}
}
```