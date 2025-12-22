## [flavor_mlo.11] 北意大利的崛起势力

**时间范围**：1337.4.1 - 1339.12.30（每月 90% 概率触发）

**触发条件**：
- 国家拥有米兰地区（`location:milano`）

**关键效果**：
- **选项 A（历史选项）**：
  - 米兰地区获得“非常微弱的繁荣”加成（`prosperity_very_weak_bonus`）
  - 社会价值观“中央集权 vs 地方分权”向左轻微移动（`societal_value_minor_move_to_left`）
- **选项 B**：
  - 贵族阶层获得“轻微的满意度”加成（`estate_satisfaction_mild_bonus`）
  - 社会价值观“中央集权 vs 地方分权”向右轻微移动（`societal_value_minor_move_to_right`）

**背景介绍**：
14世纪中叶，米兰公国在维斯孔蒂家族的统治下逐渐成为北意大利的一支重要政治与经济力量。这一时期，米兰通过强化中央集权、发展城市经济与贸易，巩固了其在伦巴第地区的领导地位，为其后续的扩张奠定了基础。本事件反映了米兰在地区权力结构变化中的关键抉择：是进一步集中权力以推动发展，还是安抚传统贵族以维持稳定。

**完整事件代码**：
```plaintext
flavor_mlo.11 = { #A Growing Power in Northern Italy
	type = country_event
	title = flavor_mlo.11.title
	desc = flavor_mlo.11.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = MLO
		from = 1337.4.1
		to = 1339.12.30
		monthly_chance = 90
	}

	trigger = {
		owns = location:milano
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mlo.11.a
		historical_option = yes
		location:milano = {
			change_prosperity = prosperity_very_weak_bonus
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
	}

	option = {
		name = flavor_mlo.11.b

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_right }
	}
}
```