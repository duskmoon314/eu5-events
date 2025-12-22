## flavor_mos.103 莫斯科苏哈列夫塔的建立

**时间范围**：1700.1.1 - 1800.1.1 （每月 1% 概率）

**触发条件**：
- 国家为 `MOS`（莫斯科）或 `RUS`（俄罗斯）。
- 省份 `moscow`（莫斯科）的拥有者和控制者均为本国。
- 满足以下任一条件：
  - 社会价值观 `land_vs_naval`（陆军对海军）大于 10。
  - 本国任何军队单位中，拥有超过 10 艘 `sub_unit_category:navy_heavy_ship`（海军重型舰船）。

**关键效果**：
- **选项 A (历史选项)**：
  - 设置变量 `sukharev_tower` 为 1。
  - 在莫斯科省建造建筑 `building_type:sukharev_tower`（苏哈列夫塔）。
  - 如果角色 `mos_james_bruce`（詹姆斯·布鲁斯）存活且在政府内阁中，则获得 `research_progress_mild_bonus`（轻度研究进度加成）。
- **选项 B**：
  - 将社会价值观 `land_vs_naval`（陆军对海军）向“左”侧（即更偏向陆军）调整。
- **选项 C**：
  - 触发条件：社会价值观 `traditionalist_vs_innovative`（传统对创新）大于 10。
  - 设置变量 `sukharev_tower` 为 1。
  - 在莫斯科省建造建筑 `building_type:sukharev_tower`（苏哈列夫塔），并获得 `development_mild_bonus`（轻度发展度加成）。
  - 如果角色 `mos_james_bruce`（詹姆斯·布鲁斯）存活且在政府内阁中，则获得 `research_progress_mild_bonus`（轻度研究进度加成）。

**背景介绍**：
该事件模拟了18世纪俄罗斯帝国在莫斯科建造苏哈列夫塔的历史可能性。苏哈列夫塔是莫斯科一座著名的历史建筑，最初作为纳雷什金巴洛克风格的城门塔楼和导航学校而建，象征着彼得大帝时代对科学、教育和军事改革的重视。事件选项反映了国家在陆军与海军发展、传统与创新之间的战略抉择，以及杰出人物（如苏格兰裔探险家詹姆斯·布鲁斯）对科技发展的潜在影响。

**完整事件代码**：
```plaintext
flavor_mos.103 = {
	type = country_event

	title = flavor_mos.103.title
	desc = flavor_mos.103.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1700.1.1
		to = 1800.1.1
		monthly_chance = 1
	}

	trigger = {

		location:moscow = {
			owner = root
			controller = root
		}

		OR = {
			societal_value:land_vs_naval > 10
			any_unit = {
				any_sub_unit = {
					count > 10
					is_ship = yes
					sub_unit_category = sub_unit_category:navy_heavy_ship
				}
			}
		}

	}

	immediate = {

		location:moscow = {
			save_scope_as = target_location
		}

		character:mos_james_bruce ?= {
			save_scope_as = james_bruce
		}

	}

	option = {
		name = flavor_mos.103.a
		historical_option = yes

		set_variable = {
			name = sukharev_tower
			value = 1
		}

		location:moscow = {
			construct_building = {
				building_type = building_type:sukharev_tower
			}
		}

		if = {
			limit = {
				character:mos_james_bruce ?= {
					is_alive = yes
					in_cabinet = yes
				}
			}
			add_research_progress = research_progress_mild_bonus
			custom_tooltip = flavor_mos.103.tt1
		}

		ai_chance = {
			factor = 1
		}

	}

	option = {
	name = flavor_mos.103.b

		change_societal_value = {
			type = land_vs_naval
			value = societal_value_move_to_left
		}

		ai_chance = {
			factor = 0.5
		}

	}

	option = {
		name = flavor_mos.103.c
		trigger = {
			societal_value:traditionalist_vs_innovative > 10
		}

		set_variable = {
			name = sukharev_tower
			value = 1
		}

		location:moscow = {
			construct_building = {
				building_type = building_type:sukharev_tower
			}
			change_development = development_mild_bonus
		}

		custom_tooltip = flavor_mos.103.tt2

		if = {
			limit = {
				character:mos_james_bruce ?= {
					is_alive = yes
					in_cabinet = yes
				}
			}
			add_research_progress = research_progress_mild_bonus
			custom_tooltip = flavor_mos.103.tt1
		}

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.103.historical_info

}
```