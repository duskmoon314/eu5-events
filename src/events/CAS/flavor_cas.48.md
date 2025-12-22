## flavor_cas.48 托罗法

**时间范围**：1505.1.1 - 1600.1.1（每月 3% 概率）

**触发条件**：
- 托罗（toro）地区：
  - 其所有者必须是触发事件的国家（即玩家或AI国家）。
  - 该地点的等级必须是城市（`location_rank = location_rank:city`）。

**关键效果**：
- **选项 A**：
  - 添加政策：`leyes_de_toro_policy`。
  - 使托罗地区获得温和的繁荣度加成（`change_prosperity = prosperity_mild_bonus`）。
- **选项 B**：
  - 获得温和的稳定度加成（`add_stability = stability_mild_bonus`）。

**背景介绍**：
托罗法是西班牙王国在1505年颁布的一部重要法典，由卡斯蒂利亚女王胡安娜一世在托罗城召集的议会中批准。这部法律汇编了卡斯蒂利亚王国的既有法律和惯例，旨在统一和明确王国的司法体系，对继承法、财产权和诉讼程序等方面进行了系统化规定。它在西班牙法律史上具有里程碑意义，其影响持续了数个世纪。

**完整事件代码**：
```txt
flavor_cas.48 = { #Leyes de Toro
	type = country_event
	title = flavor_cas.48.title
	desc = flavor_cas.48.desc
	historical_info = flavor_cas.48.historical_info
	image = "gfx/interface/illustrations/institutions/legalism.dds"

	dynamic_historical_event = {
		tag = SPA
		from = 1505.1.1
		to = 1600.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		location:toro = {
			owner ?= root
			location_rank = location_rank:city
		}
	}

	immediate = {
		location:toro = {
			save_scope_as = target_location
		}

		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		unlock_policy_effect = {
			type = leyes_de_toro_policy
		}
	}

	option = {
		name = flavor_cas.48.a

		add_policy = policy:leyes_de_toro_policy

		scope:target_location = {
			change_prosperity = prosperity_mild_bonus
		}
	}

	option = {
		name = flavor_cas.48.b

		add_stability = stability_mild_bonus
	}
}
```