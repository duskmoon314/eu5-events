## flavor_cas.115 仲裁者运动

**时间范围**：1575.1.1 - 1700.1.1（每月 1% 概率）

**触发条件**：
- 事件仅能触发一次。
- 动态历史事件限定：国家标签为 `CAS`（卡斯蒂利亚）或 `SPA`（西班牙）。
- 触发时间在1575年1月1日至1700年1月1日之间。

**关键效果**：
- **选项 A (历史选项)**：
  - 获得少量研究进度加成。
  - 社会价值观发生显著变化：
    - `传统主义 vs 创新` 大幅向右（创新方向）移动。
    - `资本经济 vs 传统经济` 大幅向左（传统经济方向）移动。
  - 贵族阶层满意度遭受严重惩罚。
- **选项 B**：
  - 社会价值观发生变化：
    - `传统主义 vs 创新` 向左（传统主义方向）移动。
    - `资本经济 vs 传统经济` 向右（资本经济方向）移动。
  - 贵族阶层满意度获得小幅加成。

**背景介绍**：
“仲裁者”是16世纪末至17世纪西班牙帝国出现的一群改革派思想家和批评家。面对帝国因连年战争、经济衰退和社会矛盾激化而显露的颓势，他们撰写大量报告和建议书，批判政府的财政政策、经济管理和社会结构，主张进行深刻改革以振兴国家。这一运动反映了西班牙黄金时代末期，知识阶层对国家危机的反思与寻求出路的努力。

**完整事件代码**：
```plaintext
flavor_cas.115 = { #The Arbitristas
	type = country_event
	title = flavor_cas.115.title
	desc = flavor_cas.115.desc

	fire_only_once = yes

	historical_info = flavor_cas.115.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1575.1.1
		to = 1700.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_cas.115.a
		historical_option = yes
		add_research_progress = research_progress_mild_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_large_move_to_right }
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_large_move_to_left }
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
	}

	option = {
		name = flavor_cas.115.b
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_left }
		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_move_to_right }
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}
}
```