## [flavor_brapru.13] 波茨坦敕令

**时间范围**：1650.1.1 - 1700.1.1（每月 5% 概率）

**触发条件**：
- 拥有柏林地区 (`owns = location:berlin`)
- 国家宗教为新教 (`is_protestant = yes`)
- 拥有超过5个非农村地区 (`num_of_non_rural > 5`)

**关键效果**：
- **选项 A (历史选项)**：
  - 柏林地区获得持续20年的“欢迎难民”修正 (`refugees_welcome`)，效果可叠加延长。
  - 从欧洲大陆上所有拥有路德宗或加尔文宗人口的省份中，按人口排序，选取最多（总省份数/4，向上取整）的省份。
  - 从这些省份中，路德宗人口将向首都省份迁移（强度0.1，持续60个月）。
  - 从这些省份中，加尔文宗人口将向首都省份迁移（强度0.1，持续60个月）。
  - 所有欧洲的、信奉天主教的国家将对我国产生“普鲁士波茨坦敕令”意见修正 (`pru_edict_of_potsdam_opinion`)。
- **选项 B**：
  - 损失少量威望 (`add_prestige = prestige_mild_penalty`)。
  - 社会价值观向“好战”方向轻微移动 (`change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_minor_move_to_right }`)。

**背景介绍**：
波茨坦敕令是勃兰登堡选帝侯（后来的普鲁士）腓特烈·威廉于1685年颁布的法令。该法令旨在吸引因法国国王路易十四废除《南特敕令》而遭受迫害的法国胡格诺派（加尔文宗）难民前来定居。敕令为这些难民提供了广泛的宗教自由、税收减免和经济特权，促使大量技术工匠、商人和专业人士涌入勃兰登堡-普鲁士，极大地促进了当地经济、文化和军事的发展。

**完整事件代码**：
```javascript
flavor_brapru.13 = { #Edict of Potsdam
	type = country_event
	title = flavor_brapru.13.title
	desc = flavor_brapru.13.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BRA
		tag = PRU
		from = 1650.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:clergy   background = pop_type:clergy }
		every_province_definition = {
			limit = {
				continent = continent:europe
			}
			every_province_in_province_definition = {
				limit = {
					OR = {
						religion_percentage = {
							religion = religion:lutheran
							value > 0
						}
						religion_percentage = {
							religion = religion:calvinist
							value > 0
						}
					}
				}
				add_to_list = protestant_provinces_list
			}
		}
	}

	trigger = {
		owns = location:berlin
		is_protestant = yes
		num_of_non_rural > 5
	}

	option = {
		name = flavor_brapru.13.a
		historical_option = yes


		location:berlin = {
			add_location_modifier = {
				modifier = refugees_welcome
				years = 20
				mode = add_and_extend
			}
		}
		ordered_in_list = {
			list = protestant_provinces_list
			order_by = population

			max = {
				value = num_provinces
				divide = 4
				ceiling = yes
			}

			if = {
				limit = {
					religion_percentage = {
						religion = religion:lutheran
						value > 0
					}
				}

				add_migration = {
					owner = prev
					from = province_definition
					to = root.capital.province_definition
					religion = religion:lutheran
					amount = 0.1
					months = 60
				}

			}

			if = {
				limit = {
					religion_percentage = {
						religion = religion:calvinist
						value > 0
					}
				}

				add_migration = {
					owner = prev
					from = province_definition
					to = root.capital.province_definition
					religion = religion:calvinist
					amount = 0.1
					months = 60
				}

			}
		}

		custom_tooltip = {
			text = flavor_brapru.13.a.tt
			every_known_country = {
				limit = {
					religion = religion:catholic
					capital ?= {
						continent = continent:europe
					}
				}
				add_opinion = { target = root modifier = pru_edict_of_potsdam_opinion }
			}
		}
	}

	option = {
		name = flavor_brapru.13.b
		add_prestige = prestige_mild_penalty
		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_minor_move_to_right }
	}
}
```