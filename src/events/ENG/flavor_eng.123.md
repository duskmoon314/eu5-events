## flavor_eng.123 修道院改革

**时间范围**：1530.1.1 - 1550.1.1
**触发概率**：每月 5% 概率

**触发条件**：
- 国家宗教为以下之一：加尔文宗、圣公会、路德宗、罗拉德派。
- 国内至少拥有一座修道院建筑。
- 国家拥有 `can_have_monasteries` 修正。
- 人物 `eng_thomas_cromwell` 存活且在政府内阁中。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加 `clergy_estate`（教士阶层）大量满意度。
  - 在不列颠地区所有拥有修道院的省份，为所有属于本国的 `clergy`（教士）阶层人口增加巨量人口满意度。
- **选项 B**：
  - 设置变量 `austere_monastic_life = 1`。
  - 减少 `clergy_estate`（教士阶层）大量满意度。
  - 授予阶层特权 `estate_privilege:austere_monastic_life`（苦修生活）。
  - 在不列颠地区所有拥有修道院的省份，将所有识字率大于等于5的 `clergy`（教士）阶层人口转变为 `peasants`（农民）阶层。

**背景介绍**：
该事件模拟了16世纪上半叶，英格兰在宗教改革背景下对国内修道院体系的处理。当时，以托马斯·克伦威尔为代表的人物推动了解散修道院的进程，旨在削弱天主教会势力，将教会财产收归王室，并推进新教改革。事件反映了君主在改革过程中面临的选择：是安抚教士阶层以维持稳定，还是推行激进的改革措施，强制推行苦修生活并改造教士群体，这将对国家宗教格局和社会结构产生深远影响。

**完整事件代码**：
```pdx
flavor_eng.123 = {
	hide_portraits = yes
	type = country_event

	title = flavor_eng.123.title
	desc = flavor_eng.123.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1530.1.1
		to = 1550.1.1
		monthly_chance = 5
	}

	trigger = {

		OR = {
			religion = religion:calvinist
			religion = religion:anglican
			religion = religion:lutheran
			religion = religion:lollardy
		}

		total_effective_building_levels:monastery > 0
		modifier:can_have_monasteries = yes

		character:eng_thomas_cromwell ?= { is_alive = yes in_cabinet = yes }

	}
	
	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		set_variable = { name = num_of_monasteries value = 0 }

		every_owned_location = {
			limit = {
				region = region:great_britain_region
				has_building_with_at_least_one_level = monastery
			}
			root = { change_variable = { name = num_of_monasteries add = 1 } }
		}

		capital = { save_scope_as = target_location }

		character:eng_thomas_cromwell ?= { save_scope_as = thomas_cromwell }

	}

	option = {
		name = flavor_eng.123.a
		historical_option = yes

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }

		custom_tooltip = {
			text = flavor_eng.123.a.custom
			every_owned_location = {
				limit = {
					region = region:great_britain_region
					has_building_with_at_least_one_level = monastery
				}
				every_pop = {
					limit = {
						owner = root
						pop_type = pop_type:clergy
					}
					add_pop_satisfaction = pop_satisfaction_extreme_bonus
				}
			}
		}

	}

	option = {
		name = flavor_eng.123.b

		set_variable = { name = austere_monastic_life value = 1 }

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_penalty }

		grant_estate_privilege = estate_privilege:austere_monastic_life

		custom_tooltip = {
			text = flavor_eng.123.b.custom
			every_owned_location = {
				limit = {
					region = region:great_britain_region
					has_building_with_at_least_one_level = monastery
				}
				every_pop = {
					limit = {
						pop_type = pop_type:clergy
						pop_literacy >= 5
					}
					change_pop_type = pop_type:peasants
				}
			}
		}

		custom_tooltip = flavor_eng.123.tt

	}

	historical_info = flavor_eng.123.historical_info

}
```