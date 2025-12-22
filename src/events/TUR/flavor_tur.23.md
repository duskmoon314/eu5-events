## flavor_tur.23 卡拉曼利王朝的崛起

**时间范围**：1700.1.1 - 1850.1.1（每月 2% 概率）

**触发条件**：
- 国家文化构成中，利比亚阿拉伯文化占比大于0%。
- 拥有至少一个位于的黎波里塔尼亚地区且主流文化为利比亚阿拉伯文化的地点。
- 社会价值观“中央集权 vs 地方分权”的数值小于75。

**关键效果**：
- **选项 A (历史选项)**：
  - 艾哈迈德·卡拉曼利成为贝伊。
  - 社会价值观“中央集权 vs 地方分权”大幅向右移动（增加）。
  - 社会价值观“好战 vs 和解”小幅向右移动（增加）。
  - 国家威望获得轻微惩罚。
- **选项 B**：
  - 的黎波里塔尼亚地区爆发起义。
  - 所有位于的黎波里塔尼亚地区、由本国拥有且文化为利比亚阿拉伯文化的人口，其满意度将遭受终极惩罚。
  - 艾哈迈德·卡拉曼利被无声处决。

**背景介绍**：
在18世纪至19世纪，奥斯曼帝国对北非省份的控制逐渐松弛，地方势力开始抬头。的黎波里塔尼亚地区由利比亚阿拉伯文化主导，为地方豪强的崛起提供了土壤。卡拉曼利家族，一个具有土耳其血统的王朝，正是在这种中央权威衰落、地方分权趋势增强的背景下，试图在的黎波里建立自己的统治。此事件模拟了奥斯曼帝国统治者面临的选择：是接受并整合这个强大的地方家族以维持表面上的控制，还是拒绝他们并冒着引发当地阿拉伯人口大规模不满的风险。

**完整事件代码**：
```plaintext
flavor_tur.23 = {
	type = country_event
	title = flavor_tur.23.title
	desc = flavor_tur.23.desc

	historical_info = flavor_tur.23.historical_info


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1700.1.1
		to = 1850.1.1
		monthly_chance = 2
	}

	trigger = {
		"culture_percentage_in_country(culture:libyan_arabic_culture)" > 0
		any_owned_location = {
			area = area:tripolitania_area
			dominant_culture = culture:libyan_arabic_culture
		}

		NOT = {
			societal_value:centralization_vs_decentralization >= 75
		}
	}

	immediate = {

		create_named_dynasty = karamanli_dynasty

		create_character = {
			first_name = name_ahmad
			adm = 75
			dip = 50
			mil = 85
			female = no
			culture = culture:turkish_culture
			ethnicity = ethnicity:european_mediterranean_ethnicity
			religion = religion:sunni
			estate = estate_type:nobles_estate
			birth_location = location:tripoli
			age = 30
			script = tur_ahmed_karamanli
			save_scope_as = karamanli
			create_in_limbo = yes

			dynasty = dynasty:karamanli_dynasty
		}
	}

	option = {
		name = flavor_tur.23.a
		historical_option = yes

		custom_tooltip = {
			text = ahmed_karamanli_becomes_bey.tt
			scope:karamanli = { move_country = root }
		}

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_right
		}

		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_minor_move_to_right
		}

		add_prestige = prestige_mild_penalty
	}

	option = {
		name = flavor_tur.23.b
		custom_tooltip = {
			text = tripolitan_uprising
			every_owned_location = {
				limit = {
					area = area:tripolitania_area
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:libyan_arabic_culture
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}

		kill_character_silently = scope:karamanli
	}
}
```