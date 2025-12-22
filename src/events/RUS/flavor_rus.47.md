## flavor_rus.47 米哈伊尔·斯佩兰斯基登场

**时间范围**：1792.1.1 - 1840.1.1（每月 1% 概率）

**触发条件**：
- 玩家国家（`root`）必须拥有并控制弗拉基米尔地区（`location:vladimir`）。
- 玩家国家至少拥有一块拥有大学建筑（`building_type:university`）且已接纳启蒙运动思潮（`institution:enlightenment`）的领地。

**关键效果**：
- **历史选项** (`flavor_rus.47.a`)：
  - 将人物 **米哈伊尔·斯佩兰斯基** 移入玩家国家。
  - 如果玩家拥有并控制涅瓦地区（`location:neva`），且该地区建有科学院（`building_type:academy_of_sciences`），则斯佩兰斯基的外交能力（`dip`）永久+10。
  - 如果玩家拥有并控制涅瓦地区（`location:neva`），且该地区建有自由经济学会（`building_type:free_economic_society`），则斯佩兰斯基的行政能力（`adm`）永久+10。
- **拒绝选项** (`flavor_rus.47.b`)：
  - 秘密处决人物米哈伊尔·斯佩兰斯基。
  - 获得少量威望（`prestige_mild_bonus`）。

**背景介绍**：
此事件模拟了俄国著名政治家、改革家米哈伊尔·斯佩兰斯基的登场。斯佩兰斯基在亚历山大一世时期担任重要顾问，致力于法律和行政改革，其思想深受启蒙运动影响。事件设定在18世纪末至19世纪初，反映了俄国在接触西方启蒙思想后，国内改革派力量的兴起及其与保守势力的潜在冲突。

**完整事件代码**：
```pdx
flavor_rus.47 = {
	type = country_event
	title = flavor_rus.47.title
	desc = flavor_rus.47.desc
	image = "gfx/interface/illustrations/institutions/enlightenment.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1792.1.1
		to = 1840.1.1
		monthly_chance = 1
	}

	trigger = {

		location:vladimir = {
			owner = root
			controller = root
		}

		any_owned_location = {
			has_building = building_type:university
			has_institution = institution:enlightenment
		}
	}


	immediate = {
		location:vladimir = {
			save_scope_as = target_location
		}

		create_character = {
			first_name = name_michael
			last_name = Speransky
			adm = 89
			dip = 71
			mil = 42
			birth_date = 1772.1.1
			estate = estate_type:clergy_estate
			birth_location = location:vladimir
			save_scope_as = mikhail_speransky
			script = rus_mikhail_speransky
			create_in_limbo = yes
		}

		random_owned_location = {
			limit = {
				has_building = building_type:university
				has_institution = institution:enlightenment
			}
			save_scope_as = university_location
		}
	}

	option = {
		name = flavor_rus.47.a
		historical_option = yes

		scope:mikhail_speransky = { move_country = root }

		if = {
			limit = {
				location:neva = {
					owner = root
					controller = root
					has_building = building_type:academy_of_sciences
				}
			}
			scope:mikhail_speransky = {
				add_dip = 10
			}
			custom_tooltip = flavor_rus.47.tt2
		}

		if = {
			limit = {
				location:neva = {
					owner = root
					controller = root
					has_building = building_type:free_economic_society
				}
			}
			scope:mikhail_speransky = {
				add_adm = 10
			}
			custom_tooltip = flavor_rus.47.tt3
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_rus.47.b

		hidden_effect = { kill_character_silently = scope:mikhail_speransky }

		add_prestige = prestige_mild_bonus

		custom_tooltip = flavor_rus.47.tt4

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_rus.47.historical_info

}
```