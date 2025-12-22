## [flavor_hab.6] 召集奥地利各等级议会

**时间范围**：1400.1.1-1520.1.1（每月 50% 概率）

**触发条件**：
- 拥有以下地区：维也纳 (vienna)、格拉茨 (graz)、因斯布鲁克 (innsbruck)、利恩茨 (lienz)
- 主流或已接受文化包含：多瑙巴伐利亚文化 (danube_bavarian)、南巴伐利亚文化 (southern_bavarian)
- 已启用议会制度 (is_active_parliament = yes)

**关键效果**：
- **选项 A**：`flavor_hab.6.a`
  - 社会价值观改变：中央化 vs 地方分权 (centralization_vs_decentralization) 向左轻微移动 (societal_value_minor_move_to_left)
  - 议会议题支持度增加 0.5

**背景介绍**：
此事件模拟了哈布斯堡王朝（奥地利）在15世纪至16世纪初召集“各等级议会”（Generallandtag）的历史进程。当时，为了整合其分散的领地（如维也纳、施蒂里亚、蒂罗尔等），并协调不同文化区域（主要是巴伐利亚文化分支）的利益，统治者需要借助议会制度来加强与地方贵族、市民等各等级的联系，以推动国家治理的中央化或适应地方分权的传统。

```txt
flavor_hab.6 = { #Generallandtag
	type = country_event
	title = flavor_hab.6.title
	desc = flavor_hab.6.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1400.1.1
		to = 1520.1.1
		monthly_chance = 50
	}

	trigger = {
		owns = location:vienna
		owns = location:graz
		owns = location:innsbruck
		owns = location:lienz
		has_primary_or_accepted_culture = culture:danube_bavarian
		has_primary_or_accepted_culture = culture:southern_bavarian
		is_active_parliament = yes
	}

	option = {
		name = flavor_hab.6.a
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
		change_parliament_issue_support = 0.5
	}
}
```