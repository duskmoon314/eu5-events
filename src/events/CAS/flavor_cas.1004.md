## flavor_cas.1004 阿尔普哈拉斯战争

**时间范围**：1550.1.1 - 1640.1.1（每月 1% 概率）

**触发条件**：
- 国家宗教为天主教 (`religion:catholic`)
- 完全控制格拉纳达地区 (`area:granada_area`)
- 完全控制安达卢西亚地区 (`area:andalusia_area`)
- 拥有变量 `converted_moriscos`

**关键效果**：
- **选项 A** (`flavor_cas.1004.a`)：
  - 增加极端稳定性惩罚 (`add_stability = stability_extreme_penalty`)
  - 在格拉纳达和安达卢西亚地区，所有安达卢西文化 (`culture:andalusi`) 的人口：
    - 增加人口满意度终极惩罚 (`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`)
    - 改变人口效忠对象为 `alpujarras_rebels` 叛军 (`change_pop_allegiance = scope:alpujarras_rebels`)
  - 在 10 至 20 年后，静默触发事件 `flavor_cas.1005` (`trigger_event_silently`)

**背景介绍**：
该事件模拟了西班牙历史上著名的“阿尔普哈拉斯战争”（或称“摩里斯科人叛乱”）。在西班牙收复失地运动后，留在伊比利亚半岛的穆斯林（摩里斯科人）被迫改信天主教，但仍在格拉纳达等地区保留了大量人口与文化。1568年至1571年间，由于宗教压迫、文化同化政策以及经济剥削，安达卢西亚地区的摩里斯科人发动了大规模武装起义，史称阿尔普哈拉斯战争。事件反映了西班牙哈布斯堡王朝统治下，中央政权与地方少数族群之间的深刻矛盾，以及强制同化政策引发的剧烈社会动荡。

**完整事件代码**：
```pdx
flavor_cas.1004 = { #War of the Alpujarras
	hide_portraits = yes
	type = country_event
	title = flavor_cas.1004.title
	desc = flavor_cas.1004.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1550.1.1
		to = 1640.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
	event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		if = {
			limit = {
				NOT = {
					any_rebel = {
						rebel_name_key = alpujarras_rebels
					}
				}
			}
			create_rebel = {
				category = nationalist
				name = alpujarras_rebels
				save_scope_as = alpujarras_rebels
				culture = culture:andalusi
			}
		}
		else = {
			scope:alpujarras_rebels = {
			add_rebel_progress = 0.5
			}
		}
	}

	trigger = {
		religion = religion:catholic
		own_entire_area = area:granada_area
		own_entire_area = area:andalusia_area
		has_variable = converted_moriscos
	}

	option = {
		name = flavor_cas.1004.a

		add_stability = stability_extreme_penalty
		custom_tooltip = {
			text = alpujarras_rebels_joining
			every_owned_location = {
				limit = {
					OR = {
						area = area:granada_area
						area = area:andalusia_area
					}
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:andalusi
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
					change_pop_allegiance = scope:alpujarras_rebels
				}
			}
		}
		trigger_event_silently = {
			id = flavor_cas.1005
			years = { 10 20 }
		}
	}
}
```