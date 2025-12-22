## [flavor_rus.50] 帝国艺术学院

**时间范围**：1757.1.1 - 1800.1.1，每月 5% 概率触发

**触发条件**：
- 人物 `rus_ivan_shuvalov` 存活且在政府内阁中。
- 地区 `neva` 由玩家国家所有并控制，且其地点等级为 `town` 或 `city`。
- 西欧次大陆上至少存在一个地点，其所有国的艺术品质高于玩家国家。

**关键效果**：
- **选项 A (历史选项)**：
  - 设置变量 `imperial_academy_of_arts` 为 1。
  - 在 `neva` 地区建造建筑 `building_type:imperial_academy_of_arts`。
  - 若人物 `rus_grigory_orlov` 存活且在政府内阁中，则：
    - 保存该人物为 `grigory_orlov`。
    - 为文化添加传统 `cultural_tradition_mild_bonus`。
    - 显示自定义提示 `flavor_rus.50.tt1`。
- **选项 B**：
  - 为人物 `rus_ivan_shuvalov` 添加持续至多1年的 `excellent_minister` 特质，并增加 10 点行政点数。
  - 增加政府点数 `government_power_mild_bonus`。
- **选项 C**：
  - 推动国家向孤立主义方向倾斜。
  - 为文化添加影响力 `cultural_influence_severe_bonus`。
  - 显示自定义提示 `flavor_rus.50.tt3`。

**背景介绍**：
该事件模拟了18世纪中后期俄罗斯帝国在艺术与文化领域的发展契机。当时，俄罗斯正积极向欧洲学习，以提升自身的艺术水平与国家软实力。在伊万·舒瓦洛夫等开明贵族的推动下，圣彼得堡（涅瓦河地区）具备了建立国家级艺术机构的条件，旨在培养本土艺术人才、引进欧洲先进艺术理念，从而缩小与西欧在艺术领域的差距。事件的选择反映了国家在文化投资、官僚体系强化或文化保守主义之间的不同政策取向。

**完整事件代码**：
```pdx
flavor_rus.50 = {
	type = country_event
	title = flavor_rus.50.title
	desc = flavor_rus.50.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1757.1.1
		to = 1800.1.1
		monthly_chance = 5
	}

	trigger = {

		character:rus_ivan_shuvalov ?= {
			is_alive = yes
			in_cabinet = yes
		}

		location:neva = {
			owner = root
			controller = root
			OR = {
				location_rank = location_rank:town
				location_rank = location_rank:city
			}
		}

		sub_continent:western_europe = {
			any_location_in_sub_continent = {
				owner.country_art_quality > root.country_art_quality
			}
		}

	}

	immediate = {
		location:neva = {
			save_scope_as = target_location
		}

		character:rus_ivan_shuvalov = {
			save_scope_as = ivan_shuvalov
		}
	}

	option = {
		name = flavor_rus.50.a
		historical_option = yes

		set_variable = {
			name = imperial_academy_of_arts
			value = 1
		}

		location:neva = {
			construct_building = {
				building_type = building_type:imperial_academy_of_arts
			}
		}

		if = {
			limit = {
				character:rus_grigory_orlov ?= {
					is_alive = yes
					in_cabinet = yes
				}
			}
			character:rus_grigory_orlov = {
				save_scope_as = grigory_orlov
			}
			culture = {
				add_cultural_tradition = cultural_tradition_mild_bonus
			}
			custom_tooltip = flavor_rus.50.tt1
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_rus.50.b

		character:rus_ivan_shuvalov = {
			add_character_modifier = {
				modifier = excellent_minister
				years = -1
				mode = add_and_extend
			}
			add_adm = 10
		}

		add_government_power = government_power_mild_bonus

		ai_chance = {
			factor = 0.5
		}
	}

	option = {
		name = flavor_rus.50.c

		nudge_towards_isolationism = yes

		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
		}

		custom_tooltip = flavor_rus.50.tt3

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_rus.50.historical_info

}
```