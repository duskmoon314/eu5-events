## [flavor_ara.17] 阿拉贡议会制度化

**时间范围**：1550.1.1 - 1600.1.1 (每月 1% 概率)

**触发条件**：
- 国家为 **ARA**（阿拉贡）或 **SPA**（西班牙）。
- 已授予 `estate_privilege:justicia_de_aragon`（阿拉贡最高法官）特权。
- 国家拥有统治者。
- 满足以下任一条件：
  - 统治者总能力值 ≤ 100。
  - 正统性 ≤ 70。
  - 王权阶层 (`estate_type:crown_estate`) 影响力 ≤ 33%。
- 贵族阶层 (`estate_type:nobles_estate`) 影响力 > 50%。

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_ara.17.a`
  - 效果：
    - 政府点数：`government_power_severe_penalty`（严重惩罚）。
    - 解锁并授予 `estate_privilege:formalized_oath`（正式宣誓）特权。
    - 社会价值观 `centralization_vs_decentralization`（集权 vs 分权）：`societal_value_move_to_right`（向“分权”方向移动）。
    - 贵族阶层满意度：`estate_satisfaction_mild_bonus`（小幅增益）。
- **选项 B**：
  - 名称：`flavor_ara.17.b`
  - 效果：
    - 政府点数：`government_power_severe_bonus`（大幅增益）。
    - 稳定度：`stability_severe_penalty`（严重惩罚）。
    - 社会价值观 `centralization_vs_decentralization`（集权 vs 分权）：`societal_value_move_to_left`（向“集权”方向移动）。
    - 贵族阶层满意度：`estate_satisfaction_severe_penalty`（严重惩罚）。

**背景介绍**：
该事件模拟了16世纪中后期，阿拉贡王国（或其继承者西班牙）内部权力结构的关键时刻。当王权相对衰弱（表现为统治者能力不足、合法性低或王权阶层影响力小），而贵族阶层势力强大时，历史上存在的“阿拉贡最高法官”特权制度可能被进一步强化，演变为更正式的“议会宣誓”制度。这代表了地方贵族与封建特权对中央王权的制度化制约，是国家走向更分权化治理的一个历史节点。玩家需要在巩固王权与安抚强大贵族之间做出抉择。

**完整事件代码**：
```pdx
flavor_ara.17 = { #Formalization of the Cortes
	type = country_event
	title = flavor_ara.17.title
	desc = flavor_ara.17.desc
	historical_info = flavor_ara.17.historical_info

	dynamic_historical_event = {
		tag = ARA
		tag = SPA
		from = 1550.1.1
		to = 1600.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		has_estate_privilege = estate_privilege:justicia_de_aragon
		has_ruler = yes
		OR = {
			ruler ?= {
				total_abilities <= 100
			}
			legitimacy <= 70
			"estate_power(estate_type:crown_estate)" <= 0.33
		}
		"estate_power(estate_type:nobles_estate)" > 0.5
	}

	fire_only_once = yes

	option = {
		name = flavor_ara.17.a
		historical_option = yes
		add_government_power = government_power_severe_penalty
		unlock_estate_privilege_effect = { type = formalized_oath }
		grant_estate_privilege = estate_privilege:formalized_oath
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_ara.17.b
		add_government_power = government_power_severe_bonus
		add_stability = stability_severe_penalty
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
	}
}
```