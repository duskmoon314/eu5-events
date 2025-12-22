## flavor_mos.102 黑海贸易与马耳他骑士团

**时间范围**：1695.1.1 - 1745.1.1（每月 5% 概率）

**触发条件**：
- 事件仅对 **MOS**（莫斯科）或 **RUS**（俄罗斯）国家触发一次。
- 国家需满足以下所有条件：
  1. 在 **黑海地区**（black_sea_area）拥有至少一个与沿海省份相邻的省份。
  2. 奥斯曼帝国（TUR）是一个大国，且其首都在君士坦丁堡。
  3. 马耳他岛（location:malta）的所有者是医院骑士团（KNI）。

**关键效果**：
- **选项 A (flavor_mos.102.a) [历史选项]**：
  - 获得少量陆军传统与海军传统加成。
  - 医院骑士团（KNI）对本国的好感度增加（opinion_united_in_faith）。
  - 显示自定义提示（flavor_mos.102.tt1）。
  - AI选择此选项的权重因子为1。
- **选项 B (flavor_mos.102.b)**：
  - **前提**：马耳他岛不是乡村定居点（rural_settlement）。
  - **效果**：在马耳他岛为本国建造1级贸易办公室（trade_office）。
  - AI选择此选项的权重因子为0.5。
- **选项 C (flavor_mos.102.c)**：
  - 获得少量威望加成。
  - AI选择此选项的权重因子为0.5。

**背景介绍**：
在18世纪初，俄罗斯帝国正寻求向黑海和地中海地区扩张其影响力与贸易网络。控制黑海沿岸并与该地区的强权（如奥斯曼帝国）互动是关键。与此同时，位于地中海战略要冲马耳他岛的医院骑士团，作为一个独立的海上军事力量，成为了各方争取合作或施加影响的对象。此事件模拟了俄罗斯（或莫斯科）在打通南方出海口、发展与地中海势力关系时所面临的外交与战略机遇。

**完整事件代码**：
```pdx
flavor_mos.102 = {
	type = country_event

	title = flavor_mos.102.title
	desc = flavor_mos.102.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1695.1.1
		to = 1745.1.1
		monthly_chance = 5
	}

	trigger = {

		area:black_sea_area = {
			any_location_in_area = {
				any_neighbor_location = {
					is_coastal = yes
					owner ?= root
				}
			}
		}

		c:TUR = {
			is_great_power = yes
			capital = location:constantinople
		}

		location:malta = {
			owner = c:KNI
		}

	}

	immediate = {

		location:malta = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_mos.102.a
		historical_option = yes

		add_army_tradition = army_tradition_mild_bonus
		add_navy_tradition = navy_tradition_mild_bonus

		c:KNI = {
			add_opinion = {
				target = root
				modifier = opinion_united_in_faith
			}
		}

		custom_tooltip = flavor_mos.102.tt1

		ai_chance = {
			factor = 1
		}

	}

	option = {
		name = flavor_mos.102.b
		trigger = {
			location:malta = {
				NOT = { location_rank = location_rank:rural_settlement }
			}
		}

		location:malta = {
			change_building_level_in_location = {
				building = building_type:trade_office
				value = 1
				owner = root
			}
		}

		ai_chance = {
			factor = 0.5
		}

	}

	option = {
		name = flavor_mos.102.c

		add_prestige = prestige_mild_bonus

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.102.historical_info

}
```