## flavor_kor.41 朝鲜文字（训民正音）的推行

**时间范围**：1400.1.1 - 1550.1.1，每月 3% 概率触发

**触发条件**：
- 国家已拥有 `kor_hangeul_alphabet` 科技（即已发明韩文/训民正音）。

**关键效果**：

**选项 A**：
- 增加 `nobles_estate`（贵族阶层）的阶层满意度（数值为 `estate_satisfaction_mild_penalty`）。
- 社会价值观 `individualism_vs_communalism`（个人主义 vs 集体主义）向右侧（个人主义方向）发生 `societal_value_large_move_to_right` 的较大幅度移动。
- 文化获得 `cultural_influence_weak_bonus`（微弱的文化影响力加成）。

**选项 B**：
- 增加 `peasants_estate`（农民阶层）的阶层满意度（数值为 `estate_satisfaction_mild_penalty`）。
- 社会价值观 `aristocracy_vs_plutocracy`（贵族政治 vs 财阀政治）向左侧（贵族政治方向）发生 `societal_value_large_move_to_left` 的较大幅度移动。
- 获得 `government_power_mild_bonus`（微弱的政府力量加成）。
- 获得国家修正 `kor_hangul_spread_halted`（韩文传播受阻），持续 30 年。

**背景介绍**：
此事件模拟了朝鲜王朝时期世宗大王创制并推行韩文（训民正音）所面临的社会抉择。新文字的推广旨在提升文化普及与行政效率，但可能遭遇来自维护汉字正统地位的贵族阶层的阻力，或需要争取广大民众的支持以巩固王权与社会稳定。事件反映了文字改革背后复杂的政治与社会力量博弈。

**完整事件代码**：
```pdx
flavor_kor.41 = {
	type = country_event
	title = flavor_kor.41.title
	desc = flavor_kor.41.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1400.1.1
		to = 1550.1.1
		monthly_chance = 3
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		has_advance = kor_hangeul_alphabet
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kor.41.a

		ai_chance = {
			factor = 0.5
			modifier = {
				factor = 0.25
				estate_satisfaction:nobles_estate < 0.3
			}
		}

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_penalty
		}

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_large_move_to_right
		}

		culture = {
			add_cultural_influence = cultural_influence_weak_bonus
		}
	}

	option = {
		name = flavor_kor.41.b

		ai_chance = {
			factor = 0.5
			modifier = {
				factor = 0.25
				estate_satisfaction:peasants_estate < 0.3
			}
		}

		add_estate_satisfaction = {
			type = estate_type:peasants_estate
			value = estate_satisfaction_mild_penalty
		}

		change_societal_value = {
			type = aristocracy_vs_plutocracy
			value = societal_value_large_move_to_left
		}

		add_government_power = government_power_mild_bonus

		add_country_modifier = {
			mode = replace
			modifier = kor_hangul_spread_halted
			years = 30
		}
	}
}
```