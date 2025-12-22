## flavor_tur.185 阿里帕夏登场

**时间范围**：1760.1.1 - 1821.1.1，每月 3% 概率触发

**触发条件**：
- 国家主流文化 **不是** 阿尔巴尼亚文化 (`culture != culture:albanian`)

**关键效果**：
- **选项 A (`flavor_tur.185.a`)**：
  - 将阿里帕夏 (`target_character`) 招募至本国。
  - 提升阿里帕夏的外交、行政、军事能力各 5-10 点。
  - 授予阿里帕夏 **高效行政官** 特质 (`trait:efficient_administrator`)。
  - 为阿尔巴尼亚文化增加 **温和增益** 的文化传统与文化影响力 (`cultural_tradition_mild_bonus`, `cultural_influence_mild_bonus`)。

- **选项 B (`flavor_tur.185.b`)**：
  - **触发前提**：在 `northern_greece_area` 地区，超过 50% 的地点为以下情况之一：本国所有、无所有者、不可拥有。
  - 在该地区人口最多的本国领地创建一个新国家。
  - 将阿里帕夏 (`target_character`) 设为新国家的统治者。
  - 新国家宗教、文化与本国相同。
  - 新国家成为本国的 **附庸国** (`subject_type:vassal`)。

- **选项 C (`flavor_tur.185.c`)**：
  - 为阿尔巴尼亚文化增加 **温和减益** 的文化传统与文化影响力 (`cultural_tradition_mild_penalty`, `cultural_influence_mild_penalty`)。
  - **流放** 阿里帕夏 (`banish_character = yes`)。

**背景介绍**：
此事件模拟了18世纪末至19世纪初，阿尔巴尼亚裔奥斯曼帝国总督阿里帕夏（Ali Pasha of Ioannina）登上历史舞台的背景。阿里帕夏以其在伊庇鲁斯地区的半自治统治、复杂的政治手腕以及与奥斯曼中央政府的博弈而闻名。事件反映了非阿尔巴尼亚文化的奥斯曼统治者如何应对这位极具能力与野心的阿尔巴尼亚军事领袖的出现，以及其可能带来的政治影响与文化融合（或冲突）。

**完整事件代码**：
```eu5
flavor_tur.185 = {
	type = country_event
	title = flavor_tur.185.title
	desc = flavor_tur.185.desc
	historical_info = flavor_tur.185.historical_info

	dynamic_historical_event = {
		tag = TUR
		from = 1760.1.1
		to = 1821.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		culture != culture:albanian
	}

	immediate = {
		location:kleisoura_epirus = {
			create_dynasty_from_location = mecohysaj_dynasty
		}
		create_character = {
			first_name = name_ali
			last_name = pasha
			dynasty = dynasty:mecohysaj_dynasty
			adm = { 50 90 }
			dip = { 50 100 }
			mil = { 40 90 }
			culture = culture:albanian
			religion = religion:sunni
			estate = estate_type:nobles_estate
			birth_location = location:kleisoura_epirus
			birth_date = 1740.7.1
			save_scope_as = target_character
			create_in_limbo = yes
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_tur.185.a

		scope:target_character = {
			move_country = root
			add_dip = { 5 10 }
			add_adm = { 5 10 }
			add_mil = { 5 10 }
			add_trait = trait:efficient_administrator
		}

		culture:albanian = {
			add_cultural_tradition = cultural_tradition_mild_bonus
			add_cultural_influence = cultural_influence_mild_bonus
		}
	}

	option = {
		name = flavor_tur.185.b

		trigger = {
			area:northern_greece_area = {
				any_location_in_area = {
					percent > 0.5
					OR = {
						owner ?= root
						has_owner = no
						is_ownable = no
					}
				}
			}
		}

		area:northern_greece_area = {
			ordered_location_in_area = {
				order_by = population
				limit = {
					owner ?= root
				}
				position = 0
				save_scope_as = capital_location
			}
		}

		scope:capital_location = {
			create_country_from_location = {
				set_capital = scope:capital_location
				set_new_ruler = scope:target_character
				change_religion = root.religion
				change_religion_for_ruler_and_family = { country = this religion = root.religion }
				change_culture = root.culture
				make_subject_of = { target = root type = subject_type:vassal }
			}
		}
	}

	option = {
		name = flavor_tur.185.c

		culture:albanian = {
			add_cultural_tradition = cultural_tradition_mild_penalty
			add_cultural_influence = cultural_influence_mild_penalty
		}

		scope:target_character = {
			banish_character = yes
		}
	}
}
```