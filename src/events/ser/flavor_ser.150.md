## flavor_ser.150 贝尔格莱德光复

**时间范围**：1340.1.1 - 1836.1.1，每月 10% 概率触发

**触发条件**：
- 事件国拥有贝尔格莱德地区。
- 贝尔格莱德地区满足以下所有条件：
  - 不是事件国的首都。
  - 由事件国控制。
  - 是事件国的核心领土。

**关键效果**：
- **选项 A (flavor_ser.150.a)**：
  - 将首都迁至贝尔格莱德地区。
  - 贝尔格莱德地区获得一次“温和”发展度提升。
  - 贝尔格莱德地区获得一次“显著”繁荣度提升。

- **选项 B (flavor_ser.150.b)**：
  - 当前首都获得一次“温和”发展度提升。
  - 当前首都获得一次“显著”繁荣度提升。

**背景介绍**：
该事件模拟了塞尔维亚重新夺回并巩固其历史核心城市贝尔格莱德的历史进程。贝尔格莱德作为战略要地，在历史上多次易手。当塞尔维亚王国或后继国家重新控制并稳固掌握该城后，统治者面临一个关键决策：是迁都至此以宣示主权并集中资源建设，还是继续以原有首都为中心，同时对新收复的领土进行奖赏性建设。这一选择将影响国家未来的政治重心与经济发展方向。

**完整事件代码**：
```pdx
flavor_ser.150 = { #The Recapture of Belgrade
	type = country_event
	title = flavor_ser.150.title
	desc = flavor_ser.150.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = SER
		from = 1340.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	immediate = {
		location:belgrad = {
			save_scope_as = target_location
		}
	}

	trigger = {
		owns = location:belgrad
		location:belgrad = {
			is_capital = no
			controller = ROOT
			is_core_of = ROOT
		}
	}

	option = {
		name = flavor_ser.150.a
		set_capital = location:belgrad
		location:belgrad = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}

	option = {
		name = flavor_ser.150.b
		capital = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}
}
```