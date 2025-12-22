## flavor_pol.3 波兰第一份报纸《波兰信使报》

**时间范围**：1640.1.1 - 1700.1.1 （每月 2% 概率）

**触发条件**：
- 国家为波兰（POL）或波兰立陶宛联邦（PLC）。
- 已研发科技“报纸”。

**关键效果**：
- **选项 A (历史选项)**：
  - 花费大量金钱（-4倍规模）。
  - 获得大量科研进度。
  - 若首都尚无“地方报社”建筑，则建造一个。
  - 人物希罗尼穆斯·皮诺奇加入我国，但被禁止进入内阁10年。
  - 社会价值观“农奴制 vs 自由民”向右移动（趋向自由民）。
- **选项 B**：
  - 花费少量金钱（-1倍规模）。
  - 若首都尚无“地方报社”建筑，则建造一个。
  - 人物希罗尼穆斯·皮诺奇加入我国，但被禁止进入内阁10年。
  - 社会价值观“农奴制 vs 自由民”向右移动（趋向自由民）。
- **选项 C**：
  - 采纳政策“新闻自由”。
  - 人物希罗尼穆斯·皮诺奇加入我国。
  - 若首都尚无“地方报社”建筑，则建造一个。
  - 社会价值观“农奴制 vs 自由民”向右移动（趋向自由民）。
- **选项 D**：
  - 采纳政策“国家垄断新闻”。
  - 秘密处决人物希罗尼穆斯·皮诺奇。
  - 社会价值观“农奴制 vs 自由民”向左移动（趋向农奴制）。

**背景介绍**：
该事件模拟了波兰立陶宛联邦第一份定期报纸《波兰信使报》的创立。由意大利裔出版商、商人希罗尼穆斯·皮诺奇于1661年在克拉科夫创办，这份报纸标志着波兰新闻业的开端，旨在传播国内外的政治、军事和文化新闻。它的出现反映了当时波兰社会对信息流通日益增长的需求，以及市民阶层（特别是资产阶级）影响力的上升，同时也与当时关于新闻自由和国家控制的广泛社会辩论紧密相连。

**完整事件代码**：
```plaintext
flavor_pol.3 = { #https://pl.wikipedia.org/wiki/Merkuriusz_Polski_Ordynaryjny
	type = country_event
	title = flavor_pol.3.title
	desc = flavor_pol.3.desc
	historical_info = flavor_pol.3.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1640.1.1
		to = 1700.1.1
		monthly_chance = 2
	}

	trigger = {
		has_advance = newspapers_advance
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		create_character = { #https://pl.wikipedia.org/wiki/Hieronim_Pinocci
			first_name = name_hieronymus
			last_name = name_pinocci
			adm = 85 dip = 91 mil = 41
			birth_date = 1612.12.31
			birth_location = location:lucca
			culture = culture:tuscan
			estate = estate_type:burghers_estate
			script = pol_hieronymus_pinocci
			save_scope_as = hieronymus_pinocci_scope
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_pol.3.a
		historical_option = yes
		change_gold_effect = { scale = -4 }
		add_research_progress = research_progress_severe_bonus
		capital = {
			if = {
				limit = {
					NOT = { has_building = building_type:local_newspaper }
				}
				change_building_level_in_location = {
					building = building_type:local_newspaper
					value = 1
				}
			}
		}
		scope:hieronymus_pinocci_scope = {
			move_country = root
			add_character_modifier = {
				modifier = banned_from_cabinet
				years = 10
				mode = add_and_extend
			}
		}
		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_right }
	}

	option = {
		name = flavor_pol.3.b
		change_gold_effect = { scale = -1 }
		capital = {
			if = {
				limit = {
					NOT = { has_building = building_type:local_newspaper }
				}
				change_building_level_in_location = {
					building = building_type:local_newspaper
					value = 1
				}
			}
		}
		scope:hieronymus_pinocci_scope = {
			move_country = root
			add_character_modifier = {
				modifier = banned_from_cabinet
				years = 10
				mode = add_and_extend
			}
		}
		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_right }
	}

	option = {
		name = flavor_pol.3.c
		add_policy = policy:free_press
		scope:hieronymus_pinocci_scope = { move_country = root }
		capital = {
			if = {
				limit = {
					NOT = { has_building = building_type:local_newspaper }
				}
				change_building_level_in_location = {
					building = building_type:local_newspaper
					value = 1
				}
			}
		}
		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_right }
	}
	option = {
		name = flavor_pol.3.d
		add_policy = policy:state_press_only
   		kill_character_silently = scope:hieronymus_pinocci_scope
		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_move_to_left }
	}
}
```