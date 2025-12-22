## flavor_tur.209 米马尔·锡南登场

**时间范围**：1520.1.1 - 1550.1.1（每月 2% 概率）

**触发条件**：
- 国家拥有大马士革（`damascus`）地区。
- 国家宗教属于穆斯林宗教组（`religion.group = religion_group:muslim`）。

**关键效果**：
- **选项 A (flavor_tur.209.a)**：
  - 将创建的人物米马尔·锡南移动至本国。
  - 在大马士革（`damascus`）地区创建一件艺术品（`create_art`）：
    - 艺术家：米马尔·锡南
    - 作品键：`sulaymaniyya_takiyya`
    - 品质：70
    - 类型：纪念碑（`work_of_art_type:monument`）
  - 减少金钱（`change_gold_effect = { scale = -2 }`）。
  - 改变社会价值观：神秘主义 vs. 法学（`mysticism_vs_jurisprudence`）向“右”（`societal_value_move_to_right`）移动。
- **选项 B (flavor_tur.209.b)**：
  - 放逐（`banish_character`）创建的人物米马尔·锡南。
  - 改变社会价值观：神秘主义 vs. 法学（`mysticism_vs_jurisprudence`）向“左”（`societal_value_move_to_left`）移动。
  - 减少少量威望（`add_prestige = prestige_mild_penalty`）。

**背景介绍**：
此事件模拟了奥斯曼帝国著名建筑师米马尔·锡南（Mimar Sinan）在帝国宫廷中崭露头角的时刻。锡南出生于1490年，在苏莱曼大帝统治时期（1520-1566年）成为首席建筑师，负责设计了包括苏莱曼尼耶清真寺在内的众多宏伟建筑，极大地塑造了奥斯曼帝国的建筑风格与城市景观。事件反映了帝国在鼎盛时期对艺术、建筑和基础设施的巨大投入，以及统治者在这方面的决策选择。

**完整事件代码**：
```pdxscript
flavor_tur.209 = {
	type = country_event
	title = flavor_tur.209.title
	desc = flavor_tur.209.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1520.1.1
		to = 1550.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	trigger = {
		owns = location:damascus
		religion.group = religion_group:muslim
	}

	immediate = {
		create_character = {
			first_name = name_mimar
			last_name = sinan
			estate = estate_type:burghers_estate
			birth_location = location:aksaray
			culture = culture:turkish_culture
			religion = religion:sunni
			birth_date = 1490.6.4
			adm = {
				30
				100
			}
			dip = {
				30
				100
			}
			mil = {
				30
				100
			}
			artist_skill = {
				0.65
				0.75
			}
			artist = architect
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_tur.209.a

		scope:target_character = { move_country = root }
		location:damascus = {
			create_art = {
				artist = scope:target_character
				key = sulaymaniyya_takiyya
				quality = 70
				type = work_of_art_type:monument
			}
		}

		change_gold_effect = { scale = -2 }
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
	}

	option = {
		name = flavor_tur.209.b
		scope:target_character = { banish_character = yes }

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_left }

		add_prestige = prestige_mild_penalty
	}
}
```