## flavor_jap.147 天章周文

**时间范围**：1440.1.1 - 1470.1.1（每月 20% 概率触发）

**触发条件**：
- 存在艺术品 `work_of_art:shokoku_ji`。
- 存在人物 `character:josetsu_painter`。

**关键效果**：
- **选项 A：水墨画中技艺相当精湛之人。**（历史选项）
  - 为所属文化添加 `cultural_influence_extreme_bonus`（文化影响力极大加成）。
  - 将事件创建的人物 `scope:target_character` 移动至本国。
  - 在首都创建一幅艺术品：
    - 艺术家：`scope:target_character`
    - 品质：80
    - 类型：绘画 (`work_of_art_type:painting`)
    - 关键标识：`reading_in_a_bamboo_grove`

**背景介绍**：
此事件描绘了日本室町时代水墨画的发展。天章周文是继如拙之后的重要画僧，被视为日本水墨画（“汉画”）的奠基者之一。事件模拟了在特定艺术环境（如相国寺艺术品及画家如拙存在）下，周文作为杰出艺术家登场，并创作出《竹斋读书图》等代表作品的过程，反映了当时禅宗文化圈对艺术创作的推动及其对日本文化产生的深远影响。

**完整事件代码**：
```pdx
flavor_jap.147 = { # Tensho Shubun
	type = country_event
	title = flavor_jap.147.title
	desc = flavor_jap.147.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1440.1.1
		to = 1470.1.1
		monthly_chance = 20
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		exists = work_of_art:shokoku_ji
		exists = character:josetsu_painter
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:burghers_estate }
		character:josetsu_painter ?= {
			save_scope_as = josetsu
		}
		create_character = {
			first_name = shubun
			create_in_limbo = yes
			adm = { 60 80 }
			dip = { 60 70 }
			mil = { 15 20 }
			culture = root.culture
			birth_location = root.capital
			religion = root.religion
			birth_date = 1403.1.1
			estate = estate_type:clergy_estate
			script = tensho_shubun
			save_scope_as = target_character
			artist_skill = 0.80
			artist = painter
		}
		capital = {
			create_art = {
				artist = scope:target_character
				quality = 80
				type = work_of_art_type:painting
				key = reading_in_a_bamboo_grove
			}
		}
	}

	option = { # A quite skilled individual in Suiboku.
		name = flavor_jap.147.a
		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_extreme_bonus
		}
		scope:target_character = { move_country = root }
		show_as_tooltip = {
			capital = {
				create_art = {
					artist = scope:target_character
					quality = 80
					type = work_of_art_type:painting
					key = reading_in_a_bamboo_grove
				}
			}
		}
	}
}
```