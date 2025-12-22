## flavor_hol.24 阿明尼乌斯与荷兰宗教论争

**时间范围**：1590.1.1 - 1620.12.31（每月 3% 概率）

**触发条件**：
- 控制乌得勒支（Utrecht）地区
- 控制莱顿（Leiden）地区
- 莱顿地区拥有大学建筑
- 国家宗教为加尔文宗（Calvinist），且该宗教已启用
- 国内加尔文宗信徒比例超过 50%

**关键效果**：
- **选项 A (flavor_hol.24.a)**：
  - 解锁加尔文宗的宗教特性“阿明尼乌主义”（Arminianism）
  - 获得稳定性增益（基础值 +0.1，乘以“灵性主义 vs 人文主义”社会价值观的系数）
  - 人物“雅各布斯·阿明尼乌斯”（James Arminius）加入我国
  - 社会价值观“灵性主义 vs 人文主义”大幅向右移动（趋向人文主义）

- **选项 B (flavor_hol.24.b)**：
  - 解锁加尔文宗的宗教特性“阿明尼乌主义”（Arminianism）
  - 遭受稳定性惩罚（基础值 -0.1，乘以“灵性主义 vs 人文主义”社会价值观的系数）
  - 人物“雅各布斯·阿明尼乌斯”被流放
  - 社会价值观“灵性主义 vs 人文主义”大幅向左移动（趋向灵性主义）

- **选项 C (flavor_hol.24.c)**：
  - **触发条件**：国家宗教为天主教（Catholic）
  - 解锁加尔文宗的宗教特性“阿明尼乌主义”（Arminianism）
  - 人物“雅各布斯·阿明尼乌斯”被流放
  - 遭受轻微的稳定性惩罚

**背景介绍**：
该事件模拟了16世纪末至17世纪初荷兰共和国时期，神学家雅各布斯·阿明尼乌斯（Jacobus Arminius）引发的宗教论争。阿明尼乌斯在莱顿大学任教期间，对主流加尔文宗预定论教义提出质疑，强调人的自由意志和上帝普世的救赎恩典，其思想后来发展为“阿明尼乌主义”，与正统加尔文宗的“戈马尔主义”形成尖锐对立，在荷兰乃至整个新教世界引发了深远的神学与政治冲突。

**完整事件代码**：
```pdx
flavor_hol.24 = {
	type = country_event
	title = flavor_hol.24.title
	desc = flavor_hol.24.desc
	historical_info = flavor_hol.24.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = NED
		tag = HOL
		from = 1590
		to = 1620
		monthly_chance = 3
	}
	trigger = {
		owns = location:utrecht
		religion:calvinist = { is_religion_enabled = yes }
		"religion_percentage_in_country(religion:calvinist)" > 0.5
		owns = location:leiden
		location:leiden = {
			has_building = building_type:university
		}
	}
	illustration_tags = {
		10 = angry
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		create_character = {
			first_name = name_james
			last_name = Arminius
			birth_date = 1560.10.10
			culture = culture:low_franconian
			birth_location = location:utrecht
			estate = estate_type:clergy_estate
			artist_skill = 0.98
			artist = philosopher
			save_scope_as = target_character
			script = jacobus_arminius
			create_in_limbo = yes
		}
	}
	option = {
		name = flavor_hol.24.a
		trigger = { NOT = { religion = religion:catholic } }
		religion:calvinist = { unlock_religious_aspect_effect = { type = arminianism } }
		add_stability = {
			value = 0.1
			multiply = root.societal_value:spiritualist_vs_humanist
		}
		scope:target_character = { move_country = root }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_right }
	}
	option = {
		name = flavor_hol.24.b
		trigger = { NOT = { religion = religion:catholic } }
		religion:calvinist = { unlock_religious_aspect_effect = { type = arminianism } }
		add_stability = {
			value = -0.1
			multiply = root.societal_value:spiritualist_vs_humanist
		}
		scope:target_character = { banish_character = yes }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_large_move_to_left }
	}
	option = {
		name = flavor_hol.24.c
		trigger = { religion = religion:catholic }
		religion:calvinist = { unlock_religious_aspect_effect = { type = arminianism } }
		scope:target_character = { banish_character = yes }
		add_stability = stability_mild_penalty
	}
}
```