## flavor_fra.2014 布拉格叛乱

**时间范围：** 1430.1.1 - 1448.1.1 (每月 20% 概率)

**触发条件：**
- 国家拥有君主。
- 国家拥有继承人。
- 继承人必须为男性，且年龄不小于21岁。
- 国家完全控制“法兰西岛地区”。

**关键效果：**
- **选项 A: 拒绝他们的要求！ (历史选项)**
  - 获得少量正统性加成。
  - 获得少量威望加成。
  - 获得少量稳定度惩罚。
  - 贵族阶层满意度遭受严重惩罚。
  - 事件生成的叛乱领袖 `praguerie_leader` 和当前继承人 `fra_heir` 将效忠于新创建的贵族叛乱势力 `praguerie_revolt_target`。
  - 在法兰西岛地区，所有效忠于本国的贵族阶层人口满意度遭受终极惩罚，并转而效忠于叛乱势力。
  - 叛乱势力 `praguerie_revolt_target` 的叛乱进度增加 0.5。

- **选项 B: 同意退位**
  - 当前继承人 `fra_heir` 成为国家的新君主。
  - 获得少量稳定度加成。
  - 贵族阶层满意度获得巨大加成。
  - 国家获得一个名为 `fra_success_of_the_praguerie_faction` 的修正，持续时间为标准年限。

**背景介绍：**
“布拉格叛乱”是法国国王查理七世统治时期发生的一场贵族叛乱。叛乱由不满国王中央集权政策、试图削弱王权的大贵族领导，其中甚至包括了王太子（未来的路易十一）。这场叛乱得名于波西米亚的胡斯战争（“布拉格”），反映了当时法国贵族对王权扩张的普遍抵制和内部的政治动荡。

**完整事件代码：**
```pdx
flavor_fra.2014 = { # The Praguerie 
	type = country_event
	title = flavor_fra.2014.title
	desc = flavor_fra.2014.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = FRA
		from = 1430.1.1
		to = 1448.1.1
		monthly_chance = 20
	}

	trigger = {
		has_ruler = yes
		has_heir = yes
		heir = {
			is_female = no
			age_in_years >= 21
		}
		own_entire_area = area:ile_de_france_area
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
            save_scope_as = fra_ruler
        }
		heir ?= {
            save_scope_as = fra_heir
        }
		create_character = {
			age = 39
			adm = { 45 62 }
			dip = { 35 70 }
			mil = { 35 65 }
			estate = estate_type:nobles_estate
			save_scope_as = praguerie_leader
		}
		create_rebel = {
			category = estate
			name = praguerie_revolt
			estate = nobles_estate
			save_scope_as = praguerie_revolt_target
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	option = { # Refuse to give into their demands!
		name = flavor_fra.2014.a
		historical_option = yes
		add_legitimacy = legitimacy_mild_bonus
		add_prestige = prestige_mild_bonus
		add_stability = stability_mild_penalty
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		scope:praguerie_leader = {
			change_character_allegiance = scope:praguerie_revolt_target
		}
		scope:fra_heir = {
			change_character_allegiance = scope:praguerie_revolt_target
		}
		custom_tooltip = {
			text = fra_praguerie_revolt_region
			area:ile_de_france_area = {
				every_location_in_area = {
					limit = {
						owner ?= root
					}
					every_pop = {
						limit = {
							owner ?= root
							pop_type = pop_type:nobles
						}
						add_pop_satisfaction = pop_satisfaction_ultimate_penalty
						change_pop_allegiance = scope:praguerie_revolt_target
					}
				}
			}
		}
		scope:praguerie_revolt_target = {
			add_rebel_progress = 0.5
		}
	}
	
	option = { # Agree to the Abdication
		name = flavor_fra.2014.b
		set_new_ruler = scope:fra_heir
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
		add_country_modifier = { modifier = fra_success_of_the_praguerie_faction years = modifier_duration_years_normal mode = add }
	}
}
```