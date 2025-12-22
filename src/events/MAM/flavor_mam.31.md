## flavor_mam.31 财政危机与改革

**时间范围**：1337.1.1 - 1453.6.1（每月 5% 概率触发）

**触发条件**：
- 国家拥有至少 5 笔贷款 (`num_loans >= 5`)

**关键效果**：
- **选项 A (`flavor_mam.31.a`)**：
  - 稳定性：遭受极端惩罚 (`add_stability = stability_extreme_penalty`)
  - 财政改革：实施极端财政改革，导致：
    - 所有省份粮食产量减少 25% (`change_province_food_percentage = -0.25`)
    - 所有省份内所有地点的繁荣度遭受严重惩罚 (`change_prosperity = prosperity_severe_penalty`)
    - 所有省份内所有属于本国的民众满意度遭受终极惩罚 (`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`)
  - 国库：获得相当于 5 倍国家税收基础的金钱 (`add_gold = { value = country_tax_base multiply = 5 }`)

- **选项 B (`flavor_mam.31.b`)**：
  - 稳定性：遭受轻微惩罚 (`add_stability = stability_mild_penalty`)
  - 财政改革：实施温和财政改革，导致：
    - 所有省份粮食产量减少 20% (`change_province_food_percentage = -0.2`)
    - 所有省份内所有地点的繁荣度遭受轻微惩罚 (`change_prosperity = prosperity_mild_penalty`)
    - 所有省份内所有属于本国的民众满意度遭受严重惩罚 (`add_pop_satisfaction = pop_satisfaction_severe_penalty`)
  - 国库：获得相当于 2 倍国家税收基础的金钱 (`add_gold = { value = country_tax_base multiply = 2 }`)

- **选项 C (`flavor_mam.31.c`)**：
  - 政府权力：遭受终极惩罚 (`add_government_power = government_power_ultimate_penalty`)

**背景介绍**：
此事件模拟了马穆鲁克苏丹国（或其他使用 `MAM` 标签的国家）在1337年至1453年间可能面临的严重财政困境。当国家债台高筑时，统治者被迫在几种痛苦的改革方案中做出抉择：要么采取极端措施快速充实国库但严重损害经济与社会稳定；要么选择相对温和的改革，以较小的稳定性代价换取部分资金并缓解经济压力；或者干脆回避改革，承受政府权威严重受损的后果。这些选择反映了中世纪晚期国家在财政危机中平衡短期生存与长期治理的艰难处境。

**完整事件代码**：
```pdx
flavor_mam.31 = {
	type = country_event
	title = flavor_mam.31.title
	desc = flavor_mam.31.desc
	fire_only_once = yes
	historical_info = flavor_mam.31.historical_info
	dynamic_historical_event = {
		tag = MAM
		from = 1337.1.1
		to = 1453.6.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 =interior
		10 = angry
	}

	trigger = {
		num_loans >= 5
	}

	immediate = {
		ruler_or_regent ?= { save_scope_as = target_character }
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mam.31.a

		add_stability = stability_extreme_penalty
		custom_tooltip = {
			text = extreme_fiscal_reforms_tt
			every_province = {
				change_province_food_percentage = -0.25
				every_location_in_province = {
					change_prosperity = prosperity_severe_penalty
					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
					}
				}
			}
		}
		add_gold = {
			value = country_tax_base
			multiply = 5
		}
	}

	option = {
		name = flavor_mam.31.b

		add_stability = stability_mild_penalty
		custom_tooltip = {
			text = mild_fiscal_reforms_tt
			every_province = {
				change_province_food_percentage = -0.2
				every_location_in_province = {
					change_prosperity = prosperity_mild_penalty
					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_severe_penalty
					}
				}
			}
		}
		add_gold = {
			value = country_tax_base
			multiply = 2
		}
	}

	option = {
		name = flavor_mam.31.c

		add_government_power = government_power_ultimate_penalty
	}
}
```