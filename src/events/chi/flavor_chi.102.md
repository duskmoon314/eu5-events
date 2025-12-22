## flavor_chi.102 清廷画师

**时间范围**：1655.1.1 - 1690.1.1 (每月 3% 概率)

**触发条件**：
- 国家是清朝 (`is_qing_china = yes`)
- 国家主流宗教不属于基督教组 (`religion.group != religion_group:christian`)
- 国内基督教组宗教人口占比超过 5% (`"religion_group_percentage_in_country(religion_group:christian)" > 0.05`)

**关键效果**：
- **选项 A (flavor_chi.102.a)**：
  - 为事件创建的人物 `吴历` 添加修正 `chi_artistic_master_of_the_qing_dynasty`。
  - 将该人物移入本国。
  - 若主流文化存在，则获得 `文化影响力轻微增益` 与 `文化传统轻微增益`。
  - 社会价值观 `精神主义 vs 人文主义` 大幅向右移动 (偏向人文主义)。
  - 国家 `稳定度轻微下降`。

- **选项 B (flavor_chi.102.b)**：
  - 社会价值观 `精神主义 vs 人文主义` 大幅向左移动 (偏向精神主义)。
  - 社会价值观 `外向 vs 内向` 大幅向右移动 (偏向外向)。
  - 将事件创建的人物 `吴历` 流放。

**背景介绍**：
此事件模拟了清初天主教徒、画家吴历（1632-1718）在清廷的潜在经历。吴历生于江苏武进，师从王时敏、王鉴，与“四王”及恽寿平合称“清初六家”。他于1681年受洗入天主教，后成为耶稣会修士，是少数兼具深厚中国传统绘画功底与天主教背景的文人。事件反映了在清朝统治下，基督教文化影响与本土文化、政治之间的微妙互动，以及统治者面对此类文化交融人物时的政策抉择。

**完整事件代码**：
```pdx
flavor_chi.102 = {
	type = country_event
	title = flavor_chi.102.title
	desc = flavor_chi.102.desc
	historical_info = flavor_chi.102.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1655.1.1
		to = 1690.1.1
		monthly_chance = 3
	}

	trigger = {
		is_qing_china = yes
		religion.group != religion_group:christian
		"religion_group_percentage_in_country(religion_group:christian)" > 0.05
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		create_character = {
			first_name = name_li4
			last_name = name_wu
			adm = { 25 100 }
			dip = { 25 100 }
			mil = { 25 100 }
			artist = artist_type:painter
			artist_skill = { 0.25 0.9 }
			birth_date = 1632.4.2
			birth_location = location:wujin
			culture = culture:wu_culture
			religion = religion:catholic
			estate = estate_type:clergy_estate
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_chi.102.a

		scope:target_character = {
			add_character_modifier = {
				modifier = chi_artistic_master_of_the_qing_dynasty
				years = -1
			}
			move_country = root
		}

		culture ?= {
			add_cultural_influence = cultural_influence_mild_bonus
			add_cultural_tradition = cultural_tradition_mild_bonus
		}

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_huge_move_to_right }

		add_stability = stability_mild_penalty
	}

	option = {
		name = flavor_chi.102.b

		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_huge_move_to_left }
		change_societal_value = { type = outward_vs_inward value = societal_value_huge_move_to_right }

		scope:target_character = {
			banish_character = yes
		}
	}
}
```