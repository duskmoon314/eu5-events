## flavor_brapru_teu.1 勃兰登堡典当诺伊马克

**时间范围**：1390.1.1 - 1410.1.1（每月 5% 概率）

**触发条件**：
- 条顿骑士团国家（`c:TEU`）存在。
- 勃兰登堡（事件所有者）未处于战争状态（`at_war = no`）。
- 勃兰登堡拥有诺伊马克地区（`province_definition:neumark_province`）内的至少一个非农村地点。

**关键效果**：
- **选项 A (历史选项)**：
  - 勃兰登堡获得一笔金币，金额为诺伊马克地区所有其拥有的地点人口总和的4倍。
  - 条顿骑士团支付等额的金币。
  - 将诺伊马克地区所有勃兰登堡拥有的地点所有权转移给条顿骑士团。
  - 触发条顿骑士团的事件 `flavor_brapru_teu.2`。
- **选项 B**：
  - 诺伊马克地区所有勃兰登堡拥有的地点获得一个持续30年的修正 `PRU_crime_ridden`。

**背景介绍**：
在14世纪末至15世纪初，勃兰登堡的霍亨索伦家族面临财政困难。诺伊马克地区作为勃兰登堡与条顿骑士团领地之间的边境区域，其控制权成为解决财政问题的一个潜在筹码。此事件模拟了勃兰登堡将诺伊马克地区典当给条顿骑士团以换取急需资金的历史可能性，这一交易深刻影响了该地区未来的政治格局。

**完整事件代码**：
```txt
flavor_brapru_teu.1 = {
	type = country_event
	title = flavor_brapru_teu.1.title
	desc = flavor_brapru_teu.1.desc
    historical_info = flavor_brapru_teu.1.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		from = 1390.1.1
		to = 1410.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}
	
	trigger = {
		country_exists = c:TEU
		at_war = no
		any_owned_non_rural_location = {
			province_definition = province_definition:neumark_province
		}
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_local_variable = {
			name = TEU_price_for_neumark
			value = 0
		}
		pru_list_of_neumark_provs = yes
		every_in_list = {
			list = list_of_neumark_locations
			limit = { owner ?= ROOT }
			change_local_variable = {
				name = TEU_price_for_neumark
				add = this.population
			}
		}
		change_local_variable = {
			name = TEU_price_for_neumark
			multiply = 4
		}
		save_scope_as = teu_from
	}

	option = {
		name = flavor_brapru_teu.1.a
		
		historical_option = yes

		custom_tooltip = TEU_pawn_neumark_to_teutons

		show_as_tooltip = {
			add_gold = local_var:TEU_price_for_neumark
			
			c:TEU = {
				add_gold = {
					value = local_var:TEU_price_for_neumark
					multiply = -1
				}
			}
			every_in_list = {
				list = list_of_neumark_locations
				limit = { owner = ROOT }
				change_location_owner = c:TEU
			}
		}

		c:TEU = { trigger_event_non_silently = flavor_brapru_teu.2 }
	}

	option = {
		name = flavor_brapru_teu.1.b

		every_in_list = {
			list = list_of_neumark_locations
			limit = { owner ?= ROOT }
			add_location_modifier = {
				modifier = PRU_crime_ridden
				years = 30
			}
		}
	}
}
```