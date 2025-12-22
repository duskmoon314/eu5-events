## [flavor_mor.1] 穆罕默德·贾祖利登场

**时间范围**：1434.1.1 - 1450.1.1（每月 1% 概率）

**触发条件**：
- 国家处于和平状态 (`at_war = no`)
- 国家未处于破产状态 (`is_during_bankruptcy = no`)
- 国家宗教属于穆斯林宗教组 (`religion.group = religion_group:muslim`)

**关键效果**：
- **选项 A (`flavor_mor.1.a`)**：
  - 将创建的人物（穆罕默德·贾祖利）移入本国。
  - 减少 4 金币。
  - 社会价值观变化：
    - 灵性主义 vs 人文主义 (`spiritualist_vs_humanist`)：向灵性主义方向移动。
    - 神秘主义 vs 法学 (`mysticism_vs_jurisprudence`)：向神秘主义方向微小移动。
- **选项 B (`flavor_mor.1.b`)**：
  - 社会价值观变化：神秘主义 vs 法学 (`mysticism_vs_jurisprudence`)：向法学方向微小移动。
  - 声望大幅降低 (`prestige_extreme_penalty`)。
  - 静默处决创建的人物（穆罕默德·贾祖利）。

**背景介绍**：
此事件模拟了15世纪上半叶，摩洛哥地区著名的苏菲派学者、诗人穆罕默德·贾祖利（Muhammad al-Jazuli）的登场。他以其重要的宗教著作《达拉伊尔·海拉特》（Dalāʼil al-Khayrāt）而闻名，该书是广泛使用的祈祷指南，对北非和西非的伊斯兰教发展产生了深远影响。事件反映了当时摩洛哥统治者可能面临的选择：是资助并接纳这位有影响力的宗教人物以增强国家的灵性权威，还是出于政治或经济考量而拒绝他。

**完整事件代码**：
```plaintext
flavor_mor.1 = {
	type = country_event
	title = flavor_mor.1.title
	desc = flavor_mor.1.desc
	historical_info = flavor_mor.1.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MOR
		from = 1434.1.1
		to = 1450.1.1
		monthly_chance = 1
	}


	trigger = {
		at_war = no
		is_during_bankruptcy = no
		religion.group = religion_group:muslim
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		create_character = {
			first_name = name_muhammad
			last_name = al_jazuli
			birth_date = 1380.6.1
			birth_location = location:noul_lamta
			create_in_limbo = yes
			artist_skill = 0.71
			artist = writer
			script = muhammad_al_jazuli_script
			save_scope_as = target_character
			estate = estate_type:clergy_estate
		}
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mor.1.a

		scope:target_character = { move_country = root }
		change_gold_effect = { scale = -4 }
		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_left
		}
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
	}

	option = {
		name = flavor_mor.1.b

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }
		add_prestige = prestige_extreme_penalty
   		kill_character_silently = scope:target_character
	}
}
```