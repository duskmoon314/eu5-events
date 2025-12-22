## flavor_rus.3 乌拉尔地区的宣称

**时间范围**：1450.1.1 - 1700.1.1（每月 5% 概率）
**触发条件**：
- 控制并拥有莫斯科地区。
- 完全拥有坦波夫、萨马拉和阿斯特拉罕三个地区。
- 存在一个已知国家，其首都位于乌拉尔地区，且其国家类型为“军队”或“地点”。

**关键效果**：
- **选项 A (历史选项)**：
    - 对每一个满足触发条件（首都位于乌拉尔地区，且国家类型为“军队”或“地点”）的已知国家：
        - 使其对俄罗斯添加“rus_claimed_land”观点修正。
        - 使其对俄罗斯添加“rus_claimed_land_antagonism”对抗修正。
        - 俄罗斯获得针对该国的“征服省份”宣战理由，目标省份为该国的首都省份。
- **选项 B**：
    - 获得“stability_mild_bonus”稳定性加成。
    - 推动国家政策向孤立主义方向调整。
- **选项 C**：
    - 对每一个首都位于乌拉尔地区的已知国家，使其对俄罗斯添加“careful_diplomatic_manouvering”观点修正。

**背景介绍**：
在莫斯科公国崛起并向东扩张的过程中，对乌拉尔山脉及其周边地区的控制权成为其巩固领土、获取资源的关键。此事件模拟了俄罗斯在完全控制伏尔加河中下游地区（坦波夫、萨马拉、阿斯特拉罕）后，与乌拉尔地区本土政治实体（可能是部落或地方政权）产生领土与势力范围冲突的历史节点。俄罗斯统治者面临抉择：是强硬宣称主权并准备军事行动，还是采取安抚或孤立的外交策略。

**完整事件代码**：
```pdx
flavor_rus.3 = {
	type = country_event
	title = flavor_rus.3.title
	desc = flavor_rus.3.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1450.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {

		location:moscow = {
			owner = root
			controller = root
		}

		own_entire_area = area:tambov_area
		own_entire_area = area:samara_area
		own_entire_area = area:astrakhan_area

		any_known_country = {
			capital.region = region:ural_region
			OR = {
				country_type = army
				country_type = location
			}
		}
	}

		illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		capital = {
			save_scope_as = target_location
		}

		event_illustration_estate_effect = { foreground = estate_type:nobles_estate	background = estate_type:nobles_estate }

	}


	option = {
		name = flavor_rus.3.a
		historical_option = yes

		every_known_country = {
			limit = {
				capital.region = region:ural_region
				OR = {
					country_type = army
					country_type = location
				}
			}
			add_opinion = {
				target = root
				modifier = rus_claimed_land
			}
			add_antagonism = {
				target = root
				modifier = rus_claimed_land_antagonism
			}
			root = {
				add_casus_belli = {
					target = prev
					type = casus_belli:cb_conquer_province
					province = prev.capital.province
				}
			}
		}

	}

	option = {
		name = flavor_rus.3.b
		add_stability = stability_mild_bonus
		nudge_towards_isolationism = yes

	}

	option = {
		name = flavor_rus.3.c

		every_known_country = {
			limit = {
				capital.region = region:ural_region
			}
			add_opinion = {
				target = root
				modifier = careful_diplomatic_manouvering
			}
		}
	}

	historical_info = flavor_rus.3.historical_info

}
```