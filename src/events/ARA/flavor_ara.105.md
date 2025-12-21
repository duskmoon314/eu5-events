## flavor_ara.105 文森特·费雷尔登场

**时间范围**：1375.1.1 - 1419.1.1 （每月 5% 概率）

**触发条件**：
- 国家拥有瓦伦西亚（`location:valencia`）地区。
- 国家至少有一个邻国（`any_neighbor_country ?= { always = yes }`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 将创建的人物“文森特·费雷尔”移动至本国。
  - 如果国家已接纳塞法迪文化（`culture:sephardi`），则移除该接纳文化。
  - 否则，国家将承受轻微的稳定度惩罚（`add_stability = stability_mild_penalty`）。
  - **隐藏效果**：对于本国所有由塞法迪文化人口构成的阶层（`pop`），其中10%的人口将分裂出来，改信天主教并皈依当地主流文化，同时所有塞法迪文化人口将遭受严重的不满惩罚（`add_pop_satisfaction = pop_satisfaction_severe_penalty`）。
- **选项 B**：
  - 将创建的人物“文森特·费雷尔”流放（`banish_character = yes`）。

**背景介绍**：
文森特·费雷尔是14世纪末至15世纪初一位极具影响力的西班牙多明我会传教士。他以其狂热的布道、对犹太人和穆斯林的强硬皈依政策以及对教会改革的呼吁而闻名。该事件模拟了这位关键宗教人物在阿拉贡王国（或控制瓦伦西亚的实体）登场的可能性，以及统治者面临的选择：是接纳这位可能引发社会动荡但能推动宗教统一的传教士，还是将其拒之门外。

**完整事件代码**：
```pdx
flavor_ara.105 = { #Vicent Ferrer
	type = country_event
	title = flavor_ara.105.title
	desc = flavor_ara.105.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ARA
		from = 1375.1.1
		to = 1419.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:valencia
		any_neighbor_country ?= { always = yes }
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		create_character = {
			first_name = name_vincent
			last_name = Ferrer
			adm = 60
			dip = 80
			mil = 20
			culture = culture:catalan
			estate = estate_type:clergy_estate
			script = ara_vincent_ferrer
			create_in_limbo = yes
			save_scope_as = target_character
		}
		location:valencia = {
			save_scope_as = target_location
		}
	}

	option = {
		historical_option = yes
		name = flavor_ara.105.a
		scope:target_character = { move_country = root }
		if = {
			limit = { has_accepted_culture = culture:sephardi }
			remove_accepted_culture = culture:sephardi
		}
		else = { add_stability = stability_mild_penalty }
		custom_tooltip = flavor_ara.105.a.tt
		hidden_effect = {
			c:ARA = {
				every_pop = {
					limit = {
						owner = root
						culture = culture:sephardi
					}
					split_pop = {
						fraction = 0.1
						religion = religion:catholic
						culture = location.dominant_culture
					}
					add_pop_satisfaction = pop_satisfaction_severe_penalty
				}
			}
		}
	}

	option = {
		name = flavor_ara.105.b
		scope:target_character = {
			banish_character = yes
		}
	}
}
```