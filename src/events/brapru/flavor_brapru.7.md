## flavor_brapru.7 公行制度的第二次机会

**时间范围**：1750.1.2 - 1780.1.1，每月 4% 概率触发

**触发条件**：
- 政府类型为 `government_type:monarchy`（君主制）。
- 已接纳 `institution:enlightenment`（启蒙运动）思潮。
- 未拥有变量 `canton_reform_done`。

**关键效果**：
- **选项 A (历史选项)**：
  - 解锁并启用政策 `policy:canton_system_policy`（公行制度政策）。
  - 贵族阶层满意度：`estate_satisfaction_severe_penalty`（严重惩罚）。
  - 农民阶层满意度：`estate_satisfaction_mild_bonus`（轻微增益）。
  - 稳定度：`stability_mild_penalty`（轻微惩罚）。
  - 威望：`prestige_mild_penalty`（轻微惩罚）。

- **选项 B**：
  - 社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）向右侧（分权方向）移动 `societal_value_minor_move_to_right`（轻微移动）。
  - 农民阶层满意度：`estate_satisfaction_extreme_penalty`（极端惩罚）。
  - 贵族阶层满意度：`estate_satisfaction_mild_bonus`（轻微增益）。
  - 稳定度：`stability_mild_bonus`（轻微增益）。
  - 威望：`prestige_mild_bonus`（轻微增益）。

**背景介绍**：
在18世纪中后期，随着启蒙思想的传播和全球贸易格局的变化，一些欧洲君主制国家开始重新审视其对外贸易管理模式。此事件模拟了一个国家（特别是勃兰登堡或普鲁士）面临是否效仿或调整类似中国“广州公行制度”的贸易垄断体系的机会。选择引入或改革此类制度，将在促进特定阶层利益的同时，引发其他阶层的不满，并对国家的稳定与声望产生影响。

**完整事件代码**：
```plaintext
flavor_brapru.7 = { #The Canton System Second Chance
	type = country_event
	title = flavor_brapru.7.title
	desc = flavor_brapru.7.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1750.1.2
		to = 1780.1.1
		monthly_chance = 4
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	trigger = {
		government_type = government_type:monarchy
		has_embraced_institution = institution:enlightenment
		NOT = {
			has_variable = canton_reform_done
		}
	}

	option = {
		name = flavor_brapru.7.a
		historical_option = yes

		unlock_policy_effect = { type = canton_system_policy }
		add_policy = policy:canton_system_policy
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_bonus }
		add_stability = stability_mild_penalty
		add_prestige = prestige_mild_penalty
	}

	option = {
		name = flavor_brapru.7.b
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_right }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_extreme_penalty }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_stability = stability_mild_bonus
		add_prestige = prestige_mild_bonus
	}
}
```