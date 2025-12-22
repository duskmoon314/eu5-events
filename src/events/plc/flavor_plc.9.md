## flavor_plc.9 亚历山大·利索夫斯基与利索夫奇克骑兵登场

**时间范围**：1605.4.1 - 1821.1.1（每月 10% 概率）

**触发条件**：
- 国家为波兰（POL）或波兰立陶宛联邦（PLC）。
- 宗教改革中，加尔文宗（calvinist）已启用。
- 国家拥有考纳斯（kaunas）地区。

**关键效果**：
- **选项 A**：
  - 花费 6 个月的国家收入（金币减少）。
  - 雇佣由亚历山大·利索夫斯基领导的“利索夫奇克骑兵”雇佣兵团。
- **选项 B**：
  - 无具体效果描述。

**背景介绍**：
该事件模拟了波兰立陶宛联邦历史上著名的军事指挥官亚历山大·利索夫斯基及其麾下精锐的“利索夫奇克”轻骑兵部队的登场。利索夫斯基是一位加尔文宗贵族，以其卓越的军事才能和领导力闻名，尤其在骑兵战术方面。他组建的利索夫奇克骑兵是一支高度机动、以突袭和游击战术著称的部队，在17世纪波兰的诸多战争中发挥了重要作用。此事件反映了波兰贵族阶层（施拉赤塔）在军事事务中的核心地位，以及宗教改革背景下，非天主教贵族在联邦军事体系中的崛起与贡献。

```txt
flavor_plc.9 = {
	type = country_event
	title = flavor_plc.9.title
	desc = flavor_plc.9.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1605.4.1
		to = 1821.1.1
		monthly_chance = 10
	}

	trigger = {
		religion:calvinist = {
			is_religion_enabled = yes
		}
		owns = location:kaunas
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			estate = estate_type:nobles_estate
			first_name = name_alexander
			birth_date = 1575.6.1
			birth_location = location:vilnius
			trait_category = general
			culture = culture:greater_polish
			religion = religion:calvinist
			dynasty = dynasty:lisowski_dynasty
			adm = { 30 40 }
			dip = { 30 40 }
			mil = { 80 90 }
			save_scope_as = target_character
		}
		create_mercenary = {
			name = pol_lisowczycy
			home = location:kaunas
			categories = {
				army_cavalry = 20
			}
			leader = scope:target_character
			cost_multiplier = 0.5
			save_scope_as = lisowczycy_scope
		}
	}

	option = {
		name = flavor_plc.9.a

		change_gold_effect = { scale = -6 }

		hire_mercenary = scope:lisowczycy_scope
	}

	option = {
		name = flavor_plc.9.b
	}
}
```