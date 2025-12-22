## flavor_tur.14 奥斯曼帝国社会改革

**时间范围**：1437.1.1 - 1537.1.1（每月 5% 概率触发）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 国家拥有统治者（`has_ruler = yes`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 社会价值观变化：
    - `capital_economy_vs_traditional_economy`（资本经济 vs 传统经济）：-10
    - `centralization_vs_decentralization`（中央集权 vs 地方分权）：-10
  - 稳定度：-20
  - 贵族阶层满意度：-0.20
- **选项 B**：
  - 社会价值观变化：
    - `centralization_vs_decentralization`（中央集权 vs 地方分权）：-5
  - 稳定度：-10
  - 贵族阶层满意度：-0.10
- **选项 C**：
  - 社会价值观变化：
    - `centralization_vs_decentralization`（中央集权 vs 地方分权）：+10
  - 稳定度：+20
  - 贵族阶层满意度：+0.20

**背景介绍**：
在1437年至1537年的百年间，奥斯曼帝国面临着深刻的社会与治理模式转型。这一时期，帝国统治阶层需要在维持传统经济结构、平衡中央与地方权力、以及安抚作为统治支柱的贵族阶层之间做出关键抉择。不同政策路径将直接影响帝国的稳定、经济模式发展方向及贵族集团对苏丹政权的支持度。

**完整事件代码**：
```plaintext
flavor_tur.14 = {
	type = country_event
	title = flavor_tur.14.title
	desc = flavor_tur.14.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.14.historical_info

	trigger = {
		at_war = no

		has_ruler = yes
	}

	option = {
		name = flavor_tur.14.a
		historical_option = yes
		change_societal_value = { type = capital_economy_vs_traditional_economy value = -10 }
		change_societal_value = { type = centralization_vs_decentralization value = -10 }
		add_stability = -20

		add_estate_satisfaction = { type = estate_type:nobles_estate value = -0.20 }
	}
	option = {
		name = flavor_tur.14.b
		change_societal_value = { type = centralization_vs_decentralization value = -5 }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = -0.10 }

		add_stability = -10
	}
	option = {
		name = flavor_tur.14.c
		change_societal_value = { type = centralization_vs_decentralization value = 10 }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = 0.20 }

		add_stability = 20
	}
}
```