## flavor_tur.138 文士短缺

**时间范围**：1637.1.1 - 1837.1.1（每月 5% 概率触发）

**触发条件**：
- 国家已拥有科技 `late_ottoman_bureaucracy`（晚期奥斯曼官僚制度）
- 国家已拥有科技 `a_reformation_janissaries_advance`（一次改革耶尼切里科技）

**关键效果**：
- **选项 A (历史选项)**：
  - 减少 6 级黄金效果
  - 增加少量政府力量
  - 添加国家修正 `recruiting_scribes`（招募文士），持续 15 年（叠加并延长模式）
  - 社会价值观 `aristocracy_vs_plutocracy`（贵族制 vs 财阀制）小幅向右移动
  - 社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）小幅向左移动

- **选项 B**：
  - 减少 3 级黄金效果
  - 增加少量陆军传统
  - 社会价值观 `belligerent_vs_conciliatory`（好战 vs 和解）极小幅向左移动

- **选项 C**：
  - 添加国家修正 `illiterate_bureaucracy`（文盲官僚），持续 15 年（叠加并延长模式）
  - 社会价值观 `spiritualist_vs_humanist`（灵性主义 vs 人文主义）小幅向右移动

**背景介绍**：
此事件反映了奥斯曼帝国在17世纪至19世纪期间，随着官僚体系的复杂化和军事改革的推进，面临合格文士（书记员、行政官员）短缺的困境。这影响了帝国的行政效率、财政管理以及社会价值观的演变，统治者需要在招募文士、加强军事或容忍官僚素质下降等不同策略间做出选择。

**完整事件代码**：
```pdx
flavor_tur.138 = { #A Scarcity of Scribes
	type = country_event
	title = flavor_tur.138.title
	desc = flavor_tur.138.desc

	historical_info = flavor_tur.138.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1637.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_advance = late_ottoman_bureaucracy
		has_advance = a_reformation_janissaries_advance
	}

	option = {
		name = flavor_tur.138.a
		historical_option = yes

		change_gold_effect = { scale = -6 }

		add_government_power = government_power_mild_bonus

		add_country_modifier = { modifier = recruiting_scribes years = 15 mode = add_and_extend }

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_minor_move_to_right }

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
	}

	option = {
		name = flavor_tur.138.b

		change_gold_effect = { scale = -3 }

		add_army_tradition = army_tradition_mild_bonus

		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_tiny_move_to_left }
	}

	option = {
		name = flavor_tur.138.c

		add_country_modifier = { modifier = illiterate_bureaucracy years = 15 mode = add_and_extend }

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_right }
	}
}
```