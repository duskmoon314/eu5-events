## flavor_dan.36 北海帝国的遗产

### 时间范围
- **起始日期**：1337年1月1日
- **结束日期**：1836年1月1日
- **触发概率**：每月 1% 概率

### 触发条件
- 玩家控制的丹麦（DAN）必须同时拥有并控制伦敦地区。
- 玩家的首都**不**位于不列颠地区。
- 玩家当前**未处于战争状态**。

### 关键效果
**选项 A**
- 将首都迁至伦敦。
- 伦敦地区获得一次温和的发展度提升。
- 伦敦地区获得一次显著的繁荣度提升。

**选项 B**
- 当前首都获得一次温和的发展度提升。
- 当前首都获得一次显著的繁荣度提升。

### 背景介绍
该事件模拟了中世纪丹麦王国（卡尔马联合）对英格兰的统治历史，即“北海帝国”时期的遗产。历史上，丹麦国王克努特大帝曾建立了一个囊括丹麦、挪威和英格兰的北海帝国。事件假设在游戏时间线内，丹麦成功维持了对英格兰核心地区（伦敦）的控制，并面临是否将统治中心南移，以巩固对这片富庶领土管理的战略抉择。

### 完整事件代码
```pdx
flavor_dan.36 = { #Legacy of the North Sea Empire
	type = country_event
	title = flavor_dan.36.title
	desc = flavor_dan.36.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DAN
		from = 1337.1.1
		to = 1836.1.1
		monthly_chance = 1
	}

	trigger = {
		location:london = {
			owner = root
			controller = root
			is_capital = no
		}
		NOT = {
			capital = { region = region:great_britain_region }
		}
		at_war = no
	}

	immediate = {
		location:london = {
		save_scope_as = target_location
		}
	}

	option = {
		name = flavor_dan.36.a
		set_capital = location:london
		location:london = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}

	option = {
		name = flavor_dan.36.b
		capital = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_severe_bonus
		}
	}
}
```