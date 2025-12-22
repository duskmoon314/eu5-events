## [flavor_mor.6] 瓦塔斯王朝阴谋

**时间范围**：1480.1.1 - 1520.1.1（每月 10% 概率触发）

**触发条件**：
- 王室领地（`estate_type:crown_estate`）的权力低于 0.5。
- 当前统治者或摄政的王朝 **不是** 瓦塔斯王朝（`wattasid_dynasty`）。
- 国家内存在至少 **两名** 成年且属于瓦塔斯王朝（`wattasid_dynasty`）的人物。

**关键效果**：
- **选项 A (flavor_mor.6.a) - 历史选项**：
  - 稳定性遭受 **终极惩罚**（`stability_ultimate_penalty`）。
  - 所有未标记为“瓦塔斯王朝反叛者”（`wattasid_revolter_var`）的瓦塔斯王朝成员：
    - 如果在内阁中，则被 **移除**。
    - 获得 **永久禁止进入内阁**（`permanently_banned_from_cabinet`）的修正，持续至游戏结束。
- **选项 B (flavor_mor.6.b)**：
  - 政府权力遭受 **微弱惩罚**（`government_power_weak_penalty`）。

**背景介绍**：
在15世纪末至16世纪初的摩洛哥，瓦塔斯王朝作为前统治家族，其成员在宫廷和地方仍保有相当的影响力。当王室领地权力衰弱，且非瓦塔斯家族的君主在位时，王朝的潜在支持者可能密谋夺回权力或扩大自身影响，对现任统治者的权威构成直接挑战。此事件反映了摩洛哥历史上王朝更迭期间常见的内部权力斗争与政治阴谋。

**完整事件代码**：
```txt
flavor_mor.6 = { #CONSPIRATION
	hide_portraits = yes
	type = country_event

	title = flavor_mor.6.title
	desc = flavor_mor.6.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1480.1.1
		to = 1520.1.1
		monthly_chance = 10
	}

	trigger = {
		"estate_power(estate_type:crown_estate)" < 0.5
		ruler_or_regent ?= { dynasty ?= { NOT = { dynasty_name = wattasid_dynasty } } }
		any_character = {
			count > 1
			exists = dynasty
			is_adult = yes
			dynasty = { dynasty_name = wattasid_dynasty }
		}
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		save_scope_as = target_country
		ruler_or_regent ?= { save_scope_as = target_character }
		random_character = {
			limit = {
				dynasty = dynasty:wattasid_dynasty
			}
			save_scope_as = target_character2
		}
		random_list = {
			10 = {}
			90 = {
				ordered_character = {
					order_by = total_abilities
					limit = {
						dynasty = dynasty:wattasid_dynasty
						is_adult = yes
					}
					set_variable = wattasid_revolter_var
				}
			}
		}
	}


	option = {
		name = flavor_mor.6.a
		add_stability = stability_ultimate_penalty
		historical_option = yes
		every_character = {
			limit = {
				dynasty = dynasty:wattasid_dynasty
				NOT = { has_variable = wattasid_revolter_var }
			}
			if = {
				limit = { in_cabinet = yes }
				prev = {
					remove_from_cabinet = prev
				}
			}
			add_character_modifier = { modifier = permanently_banned_from_cabinet years = -1 mode = add_and_extend }
		}
	}
	option = {
		name = flavor_mor.6.b

		add_government_power = government_power_weak_penalty
	}

	after = {
		trigger_event_silently = { id = flavor_mor.7 months = { 2 6 } }
	}
}
```