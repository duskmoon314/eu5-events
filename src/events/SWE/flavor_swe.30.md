## flavor_swe.30 奥洛夫·鲁德贝克与《亚特兰蒂斯》

**时间范围**：1698.1.1 - 1704.1.1（每月 10% 概率）

**触发条件**：
- 控制韦斯特罗斯（Västerås）地区
- 控制斯德哥尔摩（Stockholm）地区

**关键效果**：
- **历史选项**：选择此选项将：
  - 获得大量正统性加成
  - 获得大量文化影响力加成
  - 在斯德哥尔摩地区创建一件名为 `atland_eller_manheim` 的编年史类艺术品，由奥洛夫·鲁德贝克创作，品质为 100

**背景介绍**：
该事件模拟了瑞典学者奥洛夫·鲁德贝克（Olof Rudbeck）在17世纪末至18世纪初的活动。鲁德贝克是一位博学的医生、教授，同时也是一位充满争议的作家。他最著名的作品《亚特兰蒂斯》（Atlantica，或译《亚特兰蒂斯或曼海姆》）试图论证瑞典是传说中的亚特兰蒂斯，是欧洲文明的发源地。这一宏大但缺乏科学依据的理论在当时激发了瑞典的民族自豪感，被视为一种文化民族主义的表达。事件反映了在瑞典“伟大时代”末期，国家试图通过构建辉煌历史叙事来巩固自身地位和凝聚民族认同的努力。

**完整事件代码**：
```plaintext
flavor_swe.30 = {
	type = country_event
	title = flavor_swe.30.title
	desc = flavor_swe.30.desc
	historical_info = flavor_swe.30.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1698.1.1
		to = 1704.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:vasteras
		owns = location:stockholm
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = Olof
			last_name = Rudbeck
			adm = { 60 80}
			dip = { 60 80}
			mil = { 60 80}
			birth_date = 1630.9.13
			birth_location = location:vasteras
			artist_skill = 0.97
			artist = writer
			estate = estate_type:burghers_estate
			save_scope_as = target_artist
		}
	}
	option = {
		name = flavor_swe.30.a
		add_legitimacy = legitimacy_severe_bonus
		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
		}
		location:stockholm = {
			create_art = {
				artist = scope:target_artist
				quality = 100
				type = work_of_art_type:chronicle
				key = atland_eller_manheim
			}
		}
	}
}
```