## flavor_tur.19 奥斯曼帝国社会变革

**时间范围**：1520.1.1 - 1737.1.1（每月 5% 概率触发）

**触发条件**：
- 国家等级至少为 3 级（即王国或帝国）。
- 国家当前拥有统治者。

**关键效果**：
- **选项 A (flavor_tur.19.a) - 历史选项**：
  - 社会价值观调整：
    - `centralization_vs_decentralization`（中央集权 vs 地方分权）：轻微向左移动（倾向于中央集权）。
    - `aristocracy_vs_plutocracy`（贵族政治 vs 财阀政治）：微小向右移动（倾向于财阀政治）。
    - `mysticism_vs_jurisprudence`（神秘主义 vs 法学）：向右移动（倾向于法学）。
  - 国家稳定度：遭受轻微惩罚（下降）。
- **选项 B (flavor_tur.19.b)**：
  - 国家稳定度：获得显著增益（上升）。

**背景介绍**：
该事件模拟了奥斯曼帝国在16世纪至18世纪期间可能面临的社会与治理模式的关键抉择。这一时期，帝国在领土扩张达到顶峰后，内部面临着中央权威与地方势力、传统军事贵族与新兴商业阶层、宗教神秘主义与世俗法律体系之间的持续张力。统治者需要在这些对立的社会价值观之间做出权衡，其选择将深刻影响帝国的行政效率、社会结构和长期稳定。

**完整事件代码**：
```pdx
flavor_tur.19 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.19.title
	desc = flavor_tur.19.desc

	historical_info = flavor_tur.19.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1520.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	trigger = {
		country_rank_level >= 3

		has_ruler = yes
	}

	immediate = {

		ruler = { save_scope_as = target_character}
	}

	option = {
		name = flavor_tur.19.a
		historical_option = yes

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_tiny_move_to_right }

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }

		add_stability = stability_mild_penalty
	}

	option = {
		name = flavor_tur.19.b
		add_stability = stability_severe_bonus
	}
}
```