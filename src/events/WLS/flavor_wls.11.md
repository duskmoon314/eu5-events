## flavor_wls.11 欧文·格林杜尔登场

**时间范围**：1370.1.1 - 1400.1.1（每月 1% 概率）

**触发条件**：
- 莫蒂默王朝 (`mortimer_dynasty`) 存在。
- 与英格兰 (`c:ENG`) 接壤。

**关键效果**：
- **历史选项** (`flavor_wls.11.a`)：
  - 有50%概率为角色 `wls_owain_glyndwr` 增加20点行政能力 (`add_adm = 20`)。
  - 有50%概率为角色 `wls_owain_glyndwr` 增加20点军事能力 (`add_mil = 20`)。
  - 显示自定义提示 `flavor_wls.11.tt1`。
- **选项 B** (`flavor_wls.11.b`)：
  - 减少相当于3倍规模的金币 (`change_gold_effect = { scale = -3 }`)。
  - 为角色 `wls_owain_glyndwr` 增加30点行政能力 (`add_adm = 30`)。
  - 显示自定义提示 `flavor_wls.11.tt2`。
- **选项 C** (`flavor_wls.11.c`)：
  - 减少相当于3倍规模的金币 (`change_gold_effect = { scale = -3 }`)。
  - 为角色 `wls_owain_glyndwr` 增加30点军事能力 (`add_mil = 30`)。
  - 显示自定义提示 `flavor_wls.11.tt3`。

**背景介绍**：
该事件模拟了威尔士民族英雄欧文·格林杜尔（Owain Glyndŵr）在14世纪末登上历史舞台的背景。格林杜尔出身于马斯拉法尔王朝，是一位威尔士贵族。在英格兰（由安茹王朝统治）与威尔士边境地区关系紧张、莫蒂默家族势力存在的历史环境下，他领导了威尔士历史上最后一次大规模反抗英格兰统治的独立战争（1400-1415年），并一度被拥立为威尔士亲王。事件反映了威尔士民族意识在外部压力下的觉醒以及一位魅力型军事领袖的诞生。

**完整事件代码**：
```eu5
flavor_wls.11 = {
	type = country_event

	fire_only_once = yes

	title = flavor_wls.11.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					is_subject_of = c:ENG
					culture = culture:english
				}
				desc = flavor_wls.11.desc_subject
			}
			triggered_desc = {
				trigger = { always = yes }
				desc = flavor_wls.11.desc
			}
		}
	}

	dynamic_historical_event = {
		tag = WLS
		from = 1370.1.1
		to = 1400.1.1
		monthly_chance = 1
	}

	trigger = {

		dynasty_exists = mortimer_dynasty

		is_neighbor_of = c:ENG

	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {
			first_name = name_eugene # Owain
			dynasty = dynasty:mathrafal_dynasty
			nickname = nick_glendower
			adm = 22
			dip = 10
			mil = 45
			birth_date = 1354
			birth_location = location:montgomery # Sycharth
			culture = culture:welsh
			religion = religion:catholic
			estate = estate_type:nobles_estate
			script = wls_owain_glyndwr
			save_scope_as = owain_glyndwr
		}

		dynasty:mathrafal_dynasty = { save_scope_as = mathrafal_dynasty }

		location:montgomery = { save_scope_as = target_location }

	}

	option = {
		historical_option = yes
		name = flavor_wls.11.a

		random_list =  {
			50 = { character:wls_owain_glyndwr ?= { add_adm = 20 } }
			50 = { character:wls_owain_glyndwr ?= { add_mil = 20 } }
		}

		custom_tooltip = flavor_wls.11.tt1

	}

	option = {
		name = flavor_wls.11.b

		change_gold_effect = { scale = -3 }

		character:wls_owain_glyndwr ?= { add_adm = 30 }

		custom_tooltip = flavor_wls.11.tt2

	}

	option = {
		name = flavor_wls.11.c

		change_gold_effect = { scale = -3 }

		character:wls_owain_glyndwr ?= { add_mil = 30 }

		custom_tooltip = flavor_wls.11.tt3

	}

}
```