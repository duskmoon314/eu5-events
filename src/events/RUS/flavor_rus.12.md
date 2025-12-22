## flavor_rus.12 鲍里斯·莫罗佐夫登场

**时间范围**：1620.1.1 - 1650.1.1（每月 20% 概率）

**触发条件**：
- 玩家国家（`root`）必须拥有并控制莫斯科地区（`location:moscow`）。
- 满足以下任一条件：
  - 社会价值“贵族 vs 财阀”（`aristocracy_vs_plutocracy`）小于等于10。
  - 内阁中至少有一位属于贵族阶层（`estate_type:nobles_estate`）的人物。

**关键效果**：
- **选项 A (历史选项)**：
  - 如果国家有摄政王，则任命鲍里斯·莫罗佐夫为摄政王，并将社会价值“贵族 vs 财阀”向左（贵族方向）移动。
  - 鲍里斯·莫罗佐夫加入国家，并获得持续至其死亡的“强力行政官”（`steamroll_administrator`）人物修正。
- **选项 B**：
  - 获得少量政府点数（`government_power_mild_bonus`）。
  - 秘密处决鲍里斯·莫罗佐夫。

**背景介绍**：
鲍里斯·莫罗佐夫是17世纪俄罗斯沙皇国的重要政治人物，曾担任沙皇阿列克谢·米哈伊洛维奇的导师和摄政王。他出身贵族，在财政和行政管理方面颇有影响力，其政策倾向于加强贵族阶层的权力。本事件模拟了他在特定历史时期登上政治舞台的可能性。

**完整事件代码**：
```pdx
flavor_rus.12 = {
	type = country_event
	title = flavor_rus.12.title
	desc = flavor_rus.12.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1620.1.1
		to = 1650.1.1
		monthly_chance = 20
	}

	trigger = {
		location:moscow = {
			owner = root
			controller = root
		}

		OR = {
			societal_value:aristocracy_vs_plutocracy <= 10
			any_cabinet_character = {
				count > 0
				has_estate = estate_type:nobles_estate
			}
		}
	}

	immediate = {

		create_character = {
			first_name = name_boris
			last_name = Morozov
			adm = 81
			dip = 83
			mil = 80
			birth_date = 1590.1.1
			female = no
			estate = estate_type:nobles_estate
			birth_location = location:moscow
			script = rus_boris_morozov
			save_scope_as = boris_morozov
			create_in_limbo = yes
		}

		location:moscow = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_rus.12.a
		historical_option = yes

		if = {
			limit = {
				has_regent = yes
			}
			set_regent = scope:boris_morozov
			change_societal_value = {
				type = aristocracy_vs_plutocracy
				value = societal_value_move_to_left
			}
			custom_tooltip = flavor_rus.12.tt2
		}

		scope:boris_morozov = {
			move_country = root
			add_character_modifier = {
				modifier = steamroll_administrator
				years = -1
				mode = add_and_extend
			}
		}
		custom_tooltip = flavor_rus.12.tt3
	}

	option = {
		name = flavor_rus.12.b
		add_government_power = government_power_mild_bonus
		kill_character_silently = scope:boris_morozov
	}

	historical_info = flavor_rus.12.historical_info

}
```