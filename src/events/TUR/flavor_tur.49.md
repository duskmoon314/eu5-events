## flavor_tur.49 战利品的五分之一

**时间范围**：1337.1.1 - 1437.1.1（每月 15% 概率）

**触发条件**：
- 国家已实行奴隶制（`has_slavery = yes`）。
- 国家已掌握“征兵法案”科技（`has_advance = recruitment_law_advance`）。
- 国家未实施“奥斯曼战争奴隶税”政策（`NOT = { has_policy = ottoman_war_slave_tax }`）。

**关键效果**：
- **选项 A (flavor_tur.49.a) - 历史选项**：
  - 实施“奥斯曼战争奴隶税”政策（`add_policy = policy:ottoman_war_slave_tax`）。
  - 贵族阶层满意度大幅降低（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }`）。
  - 社会价值观向“去中心化”方向偏移（`change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }`）。
- **选项 B (flavor_tur.49.b)**：
  - 贵族阶层满意度显著提升（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }`）。
  - 社会价值观向“中央集权”方向偏移（`change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }`）。

**背景介绍**：
在奥斯曼帝国早期扩张时期，战利品的分配是维持军队士气和国家财政的重要机制。其中，“五分之一”原则规定，苏丹有权获得所有战利品（包括俘虏）的五分之一。这一制度不仅为帝国提供了稳定的奴隶来源，用于充实宫廷、军队（如耶尼切里军团）和公共工程，也深刻影响了国家与军事贵族之间的关系。实施此税能增强中央权力，但可能引发贵族的不满；反之，放弃或调整此政策则可安抚贵族，但会削弱中央对资源的控制。

**完整事件代码**：
```plaintext
flavor_tur.49 = { #A Fifth of the Spoils
	type = country_event
	title = flavor_tur.49.title
	desc = flavor_tur.49.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 15
	}

	historical_info = flavor_tur.49.historical_info

	trigger = {
		has_slavery = yes
		has_advance = recruitment_law_advance
		NOT = { has_policy = ottoman_war_slave_tax }
	}

	option = {
		name = flavor_tur.49.a
		historical_option = yes
		add_policy = policy:ottoman_war_slave_tax
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_extreme_penalty }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
	}
	option = {
		name = flavor_tur.49.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }
	}
}
```