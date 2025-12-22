## flavor_brapru.1900 强盗贵族

**时间范围**：1410.1.1 - 1500.1.1，每月 20% 概率

**触发条件**：
- 国家拥有统治者 (`has_ruler = yes`)

**关键效果**：
- **选项 A**：
    - 社会价值观变化：中央化 vs 地方分权 (`centralization_vs_decentralization`) 向“右”（即地方分权方向）大幅移动 (`societal_value_large_move_to_right`)。
    - 合法性：小幅降低 (`add_legitimacy = legitimacy_mild_penalty`)。
    - 在选定的“强盗贵族省份” (`scope:robber_baron_province`) 上设置强盗贵族动乱 (`set_robber_baron_troubles = yes`)。

**背景介绍**：
在15世纪，神圣罗马帝国内部权力分散，一些强大的地方贵族（即“强盗贵族”）常常无视中央权威，在自己的领地上行使近乎独立的权力，甚至通过劫掠和收取非法通行费来扩大财富和影响力。此事件模拟了统治者面对这些难以驾驭的地方强权时所面临的挑战，以及选择妥协或对抗所带来的不同后果。

**完整事件代码**：
```pdx
flavor_brapru.1900 = {
	hide_portraits = yes
	type = country_event
	title = flavor_brapru.1900.title
	desc = flavor_brapru.1900.desc

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1410.1.1
		to = 1500.1.1
		monthly_chance = 20
	}

	fire_only_once = yes

	trigger = {
		has_ruler = yes
	}
	immediate = {
		set_variable = PRU_robber_barons_active
		select_baron_province = yes
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:peasants_estate }
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_brapru.1900.a

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_right
		}

		add_legitimacy = legitimacy_mild_penalty

		scope:robber_baron_province = {
			set_robber_baron_troubles = yes
		}
	}
}
```