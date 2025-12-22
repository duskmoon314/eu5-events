## flavor_tur.54 海盗的诱惑

**时间范围**：1337.1.1 - 1437.1.1（每月 10% 概率触发）

**触发条件**：
- 国家政策：已启用 `state_piracy_policy`（国家海盗政策）。
- 港口数量：拥有至少 1 个港口。
- 水手收入：每月水手收入大于 0.1。
- 国家存在：拜占庭帝国（`BYZ`）和威尼斯（`VEN`）必须存在。

**关键效果**：
- **选项 A (历史选项)**：
  - 效果：损失 2 年国库收入。
  - 效果：立即获得相当于当前 3 倍月水手收入的水手。
  - 效果：获得国家修正 `pirate_shipwrights_modifier`（海盗造船师），持续 15 年（效果可叠加并延长）。
- **选项 B**：
  - 效果：损失 1 年国库收入。
  - 效果：获得国家修正 `shameless_privateering_modifier`（无耻私掠），持续 15 年（效果可叠加并延长）。
- **选项 C**：
  - 效果：获得少量稳定度提升（`stability_mild_bonus`）。
  - 效果：社会价值观 `land_vs_naval`（陆军 vs 海军）向“左”（即更偏向海军）发生小幅移动（`societal_value_minor_move_to_left`）。

**背景介绍**：
在14至15世纪，奥斯曼帝国崛起于安纳托利亚，并迅速向海洋扩张。随着其港口和海军力量的初步建立，以及拜占庭帝国和威尼斯共和国这两个海上强邻的存在，帝国面临着重要的战略抉择：是正式鼓励海盗活动以快速增强海上力量、打击对手，还是采取更温和或更保守的立场来平衡内政与外交？这一事件反映了奥斯曼帝国早期在确立其地中海霸权过程中，对海上劫掠和私掠行为的政策考量。

**完整事件代码**：
```pdx
flavor_tur.54 = { #The Pull of Piracy
	type = country_event
	title = flavor_tur.54.title
	desc = flavor_tur.54.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 10
	}

	historical_info = flavor_tur.54.historical_info

	trigger = {
		has_policy = state_piracy_policy
		num_of_ports >= 1
		monthly_sailors > 0.1
		country_exists = c:BYZ
		country_exists = c:VEN
	}

	option = {
		name = flavor_tur.54.a
		historical_option = yes
		change_gold_effect = { scale = -2 }
		add_sailors = { value = root.monthly_sailors multiply = 3 }
		add_country_modifier = { modifier = pirate_shipwrights_modifier years = 15 mode = add_and_extend }
	}

	option = {
		name = flavor_tur.54.b
		change_gold_effect = { scale = -1 }
		add_country_modifier = { modifier = shameless_privateering_modifier years = 15 mode = add_and_extend }
	}

	option = {
		name = flavor_tur.54.c
		add_stability = stability_mild_bonus
		change_societal_value = { type = land_vs_naval value = societal_value_minor_move_to_left }
	}
}
```