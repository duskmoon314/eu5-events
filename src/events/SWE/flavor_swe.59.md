## flavor_swe.59 瑞典的出版自由

**时间范围**：1732.1.1 - 1734.1.1（每月 10% 概率触发）

**触发条件**：
- 国家已实施 `free_press`（出版自由）政策。

**关键效果**：
- **选项 A (历史选项)**：
  - 文化：获得 `cultural_influence_severe_bonus`（显著的文化影响力加成）。
  - 研究：获得 `research_progress_mild_bonus`（轻微的研究进度加成）。
  - 社会价值观：`traditionalist_vs_innovative`（传统主义 vs 创新）价值观向右侧（创新方向）轻微移动。
- **选项 B**：
  - 政策：实施 `censored_press`（新闻审查）政策。
  - 稳定度：获得 `stability_mild_bonus`（轻微的稳定度加成）。
  - 社会价值观：`traditionalist_vs_innovative`（传统主义 vs 创新）价值观向左侧（传统主义方向）轻微移动。

**背景介绍**：
该事件反映了18世纪30年代瑞典在出版自由政策下的社会与文化发展。瑞典是欧洲最早引入出版自由的国家之一，这一政策促进了知识传播、文化繁荣和科学进步。事件展现了国家在鼓励思想自由与维持社会控制之间的抉择：是继续拥抱开放与创新，还是回归审查以换取稳定。

**完整事件代码**：
```pdx
flavor_swe.59 = {
	type = country_event
	title = flavor_swe.59.title
	desc = flavor_swe.59.desc

	historical_info = flavor_swe.59.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1732.1.1
		to = 1734.1.1
		monthly_chance = 10
	}

	image = "gfx/interface/illustrations/institutions/printing_press.dds"

	trigger = {
		has_policy = free_press
	}

	option = {
		name = flavor_swe.59.a
		historical_option = yes
		culture = {
			add_cultural_influence = cultural_influence_severe_bonus
		}
		add_research_progress = research_progress_mild_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_right }
	}
	option = {
		name = flavor_swe.59.b
		add_policy = policy:censored_press
		add_stability = stability_mild_bonus
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_left }
	}
}
```