## [flavor_geo.23] 格鲁吉亚日食事件

### 时间范围
1357年1月1日 - 1358年6月1日，每月有 20% 概率触发。

### 触发条件
- **国家条件**：仅限格鲁吉亚（`tag = GEO`）触发。
- **主要事件触发条件**：首都位于高加索地区（`capital.region = region:caucasus_region`）。

### 关键效果
事件提供两个选项，根据国家当前的社会价值观“传统主义 vs 创新”的数值决定哪个选项可用：

1.  **选项 A**
    *   **可用条件**：社会价值观“传统主义 vs 创新”的数值小于 50。
    *   **效果**：
        *   国家稳定性遭受极端惩罚（`add_stability = stability_extreme_penalty`）。
        *   社会价值观“传统主义 vs 创新”大幅向右（即向“创新”方向）移动（`value = societal_value_large_move_to_right`）。

2.  **选项 B**
    *   **可用条件**：社会价值观“传统主义 vs 创新”的数值大于或等于 50。
    *   **效果**：
        *   获得轻微的研究进度奖励（`add_research_progress = research_progress_mild_bonus`）。

### 背景介绍
该事件模拟了1357年至1358年间发生在格鲁吉亚的一次日食。在中世纪，日食等罕见的天文现象常被视为重要的预兆或神迹，可能引发社会的恐慌或对现有知识体系的反思。对于格鲁吉亚这样一个位于高加索地区、深受宗教和传统影响的王国而言，统治者和民众如何解读并应对这一“异象”，将直接影响国家的稳定与发展方向。事件的不同选项反映了社会在面对未知时，是倾向于固守传统（可能导致动荡），还是借此推动知识的进步。

### 完整事件代码
```pdx
flavor_geo.23 = { #Solar Eclipse of [GetCurrentYear]
	type = country_event
	title = flavor_geo.23.title
	desc = flavor_geo.23.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = GEO
		from = 1357.1.1
		to = 1358.6.1
		monthly_chance = 20
	}
	major = yes
	major_trigger = {
		capital.region = region:caucasus_region
	}

	illustration_tags = {
		10 = exterior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_geo.23.a

		trigger = {
			societal_value:traditionalist_vs_innovative < 50
		}

		add_stability = stability_extreme_penalty
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_large_move_to_right
		}
	}

	option = {
		name = flavor_geo.23.b
		trigger = {
			societal_value:traditionalist_vs_innovative >= 50
		}

		add_research_progress = research_progress_mild_bonus
	}
}
```