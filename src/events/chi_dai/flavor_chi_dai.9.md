## [flavor_chi_dai.9] 陈朝复国起义

**时间范围**：1400.1.1 - 1415.1.1，每月 5% 概率触发

**触发条件**：
- 国家控制红河三角洲地区（`red_river_delta_area`）的至少一个省份。
- 陈朝（`tran_dynasty`）中存在至少一位在世且具备成为统治者资格的成员。

**关键效果**：
- **选项 A**：立即在红河三角洲地区所有被控制的省份中，触发一场由陈朝成员领导的民族主义（`nationalist`）叛乱，叛军名为“陈朝叛乱”（`tran_rebellion`）。

**背景介绍**：
该事件模拟了15世纪初，明朝占领越南（当时称“交趾”）后，忠于前陈朝的势力试图复国的历史背景。陈朝曾是越南的统治王朝，在明朝入侵后，其残余势力与地方民众结合，在红河三角洲地区持续发动反抗明朝统治的起义，试图恢复陈氏政权。

**完整事件代码**：
```eu5
flavor_chi_dai.9 = {
	type = country_event
	title = flavor_chi_dai.9.title
	desc = flavor_chi_dai.9.desc
	historical_info = flavor_chi_dai.ho_quy_ly_historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1400.1.1
		to = 1415.1.1
		monthly_chance = 5
	}

	trigger = {
		area:red_river_delta_area = {
			any_province_in_area = {
				owner ?= ROOT
			}
		}

		dynasty:tran_dynasty ?= {
			any_character_in_dynasty = {
				is_alive = yes
				can_become_a_ruler = yes
			}
		}
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:nobles_estate }
		area:red_river_delta_area = {
			every_province_in_area = {
				limit = {
					owner ?= ROOT
				}
				add_to_list = revolt_provinces
			}
		}

		dynasty:tran_dynasty = {
			random_character_in_dynasty = {
				limit = {
					is_alive = yes
					can_become_a_ruler = yes
				}
				save_scope_as = target_character
			}
		}

		random_in_list = {
			list = revolt_provinces
			
			random_location_in_province = {
				event_illustration_poptype_effect = { foreground = pop_type:burghers   background = pop_type:burghers }
			}
		}

		create_rebel = {
			category = nationalist
			name = tran_rebellion
			culture = culture:vietnamese_culture
			save_scope_as = target_rebel
		}

		scope:target_character = {
			change_character_allegiance = scope:target_rebel
		}
	}

	option = {
		name = flavor_chi_dai.9.a
		
		create_instant_rebellion = {
			list = revolt_provinces
			rebel = scope:target_rebel
		}
	}
}
```