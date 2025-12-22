## flavor_brapru.1 柏林与科隆双子城的终结

**时间范围**：1685.1.1 - 1735.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有柏林（Berlin）地区。
- 国家社会价值观“集权化 vs 去中心化”小于 15。
- 统治者满足以下任一条件：
  - 行政能力（adm）大于等于 70。
  - 总能力值（total_abilities）大于等于 130。

**关键效果**：
- **选项 A (flavor_brapru.1.a)**：
  - 花费金钱（规模为 -2）。
  - 柏林地区获得一次“发展度弱增益”。
  - 社会价值观“集权化 vs 去中心化”向左轻微移动（向集权化方向）。
- **选项 B (flavor_brapru.1.b)**：
  - 社会价值观“集权化 vs 去中心化”向右轻微移动（向去中心化方向）。

**背景介绍**：
该事件反映了17世纪末至18世纪初，勃兰登堡-普鲁士在整合其核心领土柏林与科隆（Kölln）过程中面临的关键决策。随着国家中央集权趋势的加强，传统的城市自治与地方特权受到挑战，统治者需要在推动首都柏林的发展与维护地方传统治理结构之间做出选择。事件模拟了这一时期普鲁士国家构建过程中，中央权力与地方自治之间的张力。

**完整事件代码**：
```pdx
flavor_brapru.1 = { #The End of the Twin-Towns of Berlin and Kölln
	type = country_event
	title = flavor_brapru.1.title
	desc = flavor_brapru.1.desc
	historical_info = flavor_brapru.1.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1685.1.1
		to = 1735.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		owns = location:berlin
		societal_value:centralization_vs_decentralization < 15
		OR = {
			ruler ?= { adm >= 70 }
			ruler ?= { total_abilities >= 130 }
		}
	}

	option = {
		name = flavor_brapru.1.a
		change_gold_effect = { scale = -2 }
		location:berlin = {
			change_development = development_weak_bonus
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
	}

	option = {
		name = flavor_brapru.1.b
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_right }
	}
}
```