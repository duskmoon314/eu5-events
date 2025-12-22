## flavor_swe.53 马格努斯·埃里克松的《国家法》

**时间范围**：1340.1.1 - 1344.1.1 （每月 10% 概率触发）

**触发条件**：
- 国家为瑞典（`tag = SWE`）。
- 当前统治者是角色 `swe_magnus_eriksson`。

**关键效果**：
- **选项 A (历史选项)**：
  - 轻微推动社会价值观“集权 vs 分权”向“集权”方向移动。
  - 增加少量正统性。
  - 轻微降低贵族阶层满意度。
- **选项 B**：
  - 轻微推动社会价值观“集权 vs 分权”向“分权”方向移动。
  - 轻微增加贵族阶层满意度。

**背景介绍**：
该事件模拟了瑞典国王马格努斯·埃里克松在14世纪中期推行《国家法》（Landslag）的历史时刻。这是一部旨在统一和编纂瑞典各地法律的法规，是斯堪的纳维亚法律史上的重要里程碑。该法的推行反映了国王试图加强中央集权、统一王国治理的努力，但同时也必然触及了传统贵族和地方势力的利益与特权，引发了权力结构的调整与博弈。

**完整事件代码**：
```pdx
flavor_swe.53 = { #Magnus Eriksson's Landslag
	type = country_event
	title = flavor_swe.53.title
	desc = flavor_swe.53.desc
	historical_info = flavor_swe.53.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SWE
		from = 1340.1.1
		to = 1344.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}
	trigger = {
		ruler = character:swe_magnus_eriksson
	}
	immediate = {
		ruler ?= {
			save_scope_as = target_character
		}
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_swe.53.a
		historical_option = yes
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_minor_move_to_left	}
		add_legitimacy = legitimacy_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}

	option = {
		name = flavor_swe.53.b
		change_societal_value = { type = centralization_vs_decentralization	value = societal_value_minor_move_to_right	}
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
	}
}
```