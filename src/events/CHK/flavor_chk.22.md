## flavor_chk.22 卡霍基亚：多元文化中心

**时间范围**：1337.1.1 - 1437.1.1（每月 8% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家拥有卡霍基亚（`location:cahokia`）地区。
- 国家拥有变量 `chk_enable_strengthening_events`。
- 在伊利诺伊地区（`area:illinois_area`）内，存在至少一个满足以下条件的地点：
  - 该地点已被本国发现。
  - 该地点不属于本国所有。
  - 该地点存在至少一个部落民（`pop_type:tribesmen`）人口，且其文化为以下之一：
    - 潘卡拉鲁文化（`culture:pankararu_culture`）
    - 卡霍基亚基文化（`culture:kahokiaki_culture`）
    - 卡斯坎卡哈姆文化（`culture:kaskankaham_culture`）

**关键效果**：
- **选项：一个繁荣的社会**
  - 增加少量稳定性（`stability_mild_bonus`）。
  - 增加少量部落凝聚力（`tribal_cohesion_mild_bonus`）。
  - 触发一次人口迁移：
    - 从 `target_migration_source`（触发条件中随机选出的一个符合条件的伊利诺伊地区地点）迁移至 `target_location`（卡霍基亚）。
    - 迁移人口类型为部落民（`pop_type:tribesmen`）。
    - 迁移人口数量为 0.8。
    - 迁移持续时间为 12 个月。

**背景介绍**：
在14世纪，卡霍基亚作为北美密西西比文化的中心，其影响力辐射周边广大区域。该事件模拟了卡霍基亚强大的文化吸引力，周边不同文化背景的部落民被其繁荣的社会所吸引，主动向这个中心城市迁移。这种人口的汇聚不仅增强了卡霍基亚的劳动力与军事实力，也促进了不同文化的交流与融合，巩固了其在区域内的核心地位。

**完整事件代码**：
```eu5
flavor_chk.22 = { # A Center of Varying Cultures
	hide_portraits = yes
	type = country_event
	title = flavor_chk.22.title
	desc = flavor_chk.22.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHK
		from = 1337.1.1
		to = 1437.1.1
		monthly_chance = 8
	}

	trigger = {
		has_ruler = yes
        owns = location:cahokia
		has_variable = chk_enable_strengthening_events	
		area:illinois_area = {
			any_location_in_area = {
				is_discovered_by = root
				owner != root
				any_pop = {
					pop_type = pop_type:tribesmen
					OR = {
						culture = culture:pankararu_culture
						culture = culture:kahokiaki_culture
						culture = culture:kaskankaham_culture
					}
				}
			}
		}
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler ?= {
            save_scope_as = our_ruler
        }
		location:cahokia = { 
			save_scope_as = target_location 
		}
		area:illinois_area = {
			random_location_in_area = {
				limit = {
					is_discovered_by = root
					owner != root
					any_pop = {
						pop_type = pop_type:tribesmen
						OR = {
							culture = culture:pankararu_culture
							culture = culture:kahokiaki_culture
							culture = culture:kaskankaham_culture
						}
					}
				}
				save_scope_as = target_migration_source
			}	
		}	
	}	
	
	illustration_tags = {
		10 = happy
		10 = exterior
	}	

	option = { # A prosperous society
		name = flavor_chk.22.a	
		add_stability = stability_mild_bonus
		add_tribal_cohesion = tribal_cohesion_mild_bonus
		add_migration = {
			owner ?= ROOT #A migration tries to move the owner's own citizens.
			from = scope:target_migration_source.province_definition
			to = scope:target_location.province_definition
			type = pop_type:tribesmen
			amount = 0.800
			months = 12
		}	
	}				
}
```