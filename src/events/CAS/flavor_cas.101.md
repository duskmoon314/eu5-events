## flavor_cas.101 卡斯蒂利亚王室会议

**时间范围**：1500.1.1 - 1600.1.1，每月 5% 概率触发

**触发条件**：
- 国家拥有君主。
- 政府类型为君主制。

**关键效果**：
- **选项 A (历史选项)**：
  - 解锁政府改革效果：`royal_council_of_castile`。
  - 社会价值观变化：中央化 vs 去中央化，大幅向左移动（增加中央化）。
  - 贵族阶层满意度：严重惩罚。
- **选项 B**：
  - 增加少量稳定度。
  - 社会价值观变化：中央化 vs 去中央化，向右移动（增加去中央化）。
  - 贵族阶层满意度：小幅奖励。

**背景介绍**：
在16世纪，统一的西班牙王国（由卡斯蒂利亚和阿拉贡组成）面临着如何治理其庞大领土和整合不同法律传统的挑战。卡斯蒂利亚王室会议的建立，旨在创建一个中央化的行政与司法机构，以加强王权，统一法律，并管理日益复杂的帝国事务。这一改革是西班牙君主试图巩固权力、削弱封建贵族和地方特权的重要步骤，但也必然引发贵族阶层的不满。

**完整事件代码**：
```pdx
flavor_cas.101 = { #Royal Council of Castile
	fire_only_once = yes
	title = flavor_cas.101.title
	desc = flavor_cas.101.desc
	image = "gfx/interface/illustrations/institutions/legalism.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 5
	}

	historical_info = flavor_cas.101.historical_info

	immediate = {
		ruler = {
			save_scope_as = target_character
		}
	}

	trigger = {
		has_ruler = yes
		government_type = government_type:monarchy
	}

	option = {
		name = flavor_cas.101.a
		historical_option = yes
		unlock_government_reform_effect = { type = royal_council_of_castile }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_large_move_to_left }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
	}

	option = {
		name = flavor_cas.101.b
		add_stability = stability_mild_bonus
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
	}
}
```