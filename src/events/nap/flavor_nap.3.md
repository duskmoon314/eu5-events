## [flavor_nap.3] 文艺复兴在那不勒斯

### 时间范围
- **事件窗口**：1400.1.1 - 1500.1.1
- **触发概率**：每月 5% 概率

### 触发条件
- 国家拥有至少 1 位艺术家（`num_artists > 0`）

### 关键效果
- **选项 A**（历史选项）：
  - 文化获得“终极加成”级别的影响力提升（`add_cultural_influence = cultural_influence_ultimate_bonus`）
  - 文化获得“终极加成”级别的传统提升（`add_cultural_tradition = cultural_tradition_ultimate_bonus`）

- **选项 B**：
  - 获得“轻度加成”级别的正统性提升（`add_legitimacy = legitimacy_mild_bonus`）
  - 获得“轻度加成”级别的威望提升（`add_prestige = prestige_mild_bonus`）

### 背景介绍
该事件模拟了文艺复兴时期文化在那不勒斯及其周边地区的传播与发展。在15世纪，那不勒斯王国（NAP）与两西西里王国（TWS）作为意大利南部的重要政治实体，成为了艺术、学术与人文主义思想的重要中心。事件反映了当地统治者对艺术家的赞助以及这种赞助对国家文化底蕴与政治声望带来的不同影响路径。

### 完整事件代码
```pdx
flavor_nap.3 = { #Renaissance in Naples
	type = country_event
	title = flavor_nap.3.title
	desc = flavor_nap.3.desc

	image = "gfx/interface/illustrations/institutions/renaissance.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		tag = TWS
		from = 1400.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	trigger = {
		num_artists > 0
	}

	option = {
		name = flavor_nap.3.a
		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_ultimate_bonus
			add_cultural_tradition = cultural_tradition_ultimate_bonus
		}
	}
	option = {
		name = flavor_nap.3.b
		add_legitimacy = legitimacy_mild_bonus
		add_prestige = prestige_mild_bonus
	}
}
```