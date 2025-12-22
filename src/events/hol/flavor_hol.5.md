## flavor_hol.5 低地法兰克尼亚文化传统事件

**时间范围**：1574.1.1 - 1600.1.1（每月 3% 概率触发）

**触发条件**：
- 国家文化为 `culture:low_franconian`（低地法兰克尼亚文化）

**关键效果**：
- **选项 A** (`flavor_hol.5.a`)：
  - 减少金钱（规模系数 -6）
  - 增加少量稳定度
  - 增加大量威望
  - 为当前文化增加极大量的文化传统
- **选项 B** (`flavor_hol.5.b`)：
  - 减少少量威望

**背景介绍**：
该事件反映了16世纪晚期，具有低地法兰克尼亚文化背景的国家（如荷兰或尼德兰）在特定历史时期内，面临的文化认同、社会整合或传统强化抉择。事件通过消耗财政资源以换取文化凝聚力与国家声望，或选择维持现状但承受声望损失，模拟了这一时期文化精英或统治阶层在塑造民族传统与国家形象过程中的关键决策。

**完整事件代码**：
```pdx
flavor_hol.5 = {
	type = country_event
	title = flavor_hol.5.title
	desc = flavor_hol.5.desc
	historical_info = flavor_hol.5.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = HOL
		tag = NED
		from = 1574.1.1
		to = 1600.1.1
		monthly_chance = 3
	}
	trigger = {
		culture = culture:low_franconian
	}
	illustration_tags = {
		10 = happy
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	option = {
		name = flavor_hol.5.a
		change_gold_effect = { scale = -6 }
		add_stability = stability_mild_bonus
		add_prestige = prestige_severe_bonus
		culture = { add_cultural_tradition = cultural_tradition_extreme_bonus }
	}
	option = {
		name = flavor_hol.5.b
		add_prestige = prestige_weak_penalty
	}
}
```