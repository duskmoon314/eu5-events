## flavor_ser.70 配得上帝国的首都

**时间范围**：1375.1.1 - 1453.6.1，每月 10% 概率触发

**触发条件**：
- 国家等级为帝国 (`country_rank = country_rank:rank_empire`)
- 地点 `skopje`（斯科普里）为 `ROOT`（触发国）所有，且不是其首都 (`is_capital = no`)

**关键效果**：
- **选项 A** (`flavor_ser.70.a`)：
  - 将首都迁至 `skopje`（斯科普里）(`set_capital = location:skopje`)
  - 如果 `skopje` 不是 `ROOT` 的核心省份，则为其添加核心 (`add_core = ROOT`)
- **选项 B** (`flavor_ser.70.b`)：
  - **触发条件**：地点 `constantinople`（君士坦丁堡）为 `ROOT` 所有，且不是其首都。
  - 将首都迁至 `constantinople`（君士坦丁堡）(`set_capital = location:constantinople`)
  - 如果 `constantinople` 不是 `ROOT` 的核心省份，则为其添加核心 (`add_core = ROOT`)
- **选项 C** (`flavor_ser.70.c`)：
  - 增加少量稳定度 (`add_stability = stability_weak_bonus`)

**背景介绍**：
该事件模拟了塞尔维亚帝国在鼎盛时期面临的首都选择问题。随着帝国疆域的扩张和地位的提升，原有的首都可能已不足以彰显帝国的威望或满足其行政需求。事件提供了迁都至斯科普里或君士坦丁堡（若已控制）以匹配帝国身份的选择，或者选择维持现状以专注于内部稳定。

**完整事件代码**：
```plaintext
flavor_ser.70 = { #A Capital Befitting an Empire
	type = country_event
	title = flavor_ser.70.title
	desc = flavor_ser.70.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SER
		from = 1375.1.1
		to = 1453.6.1
		monthly_chance = 10
	}

	trigger = {
		country_rank = country_rank:rank_empire
		location:skopje = {
			is_capital = no
			owner = ROOT
		}
	}

	option = {
		name = flavor_ser.70.a

		set_capital = location:skopje
		if = {
			limit = {
				location:skopje = {
					NOT = { is_core_of = ROOT }
				}
			}
			location:skopje = { add_core = ROOT }
		}
	}

	option = {
		name = flavor_ser.70.b

		trigger = {
			location:constantinople = {
				owner = ROOT
				is_capital = no
			}
		}

		set_capital = location:constantinople
		if = {
			limit = {
				location:constantinople = {
					NOT = { is_core_of = ROOT }
				}
			}
			location:constantinople = { add_core = ROOT }
		}
	}

	option = {
		name = flavor_ser.70.c

		add_stability = stability_weak_bonus
	}
}
```