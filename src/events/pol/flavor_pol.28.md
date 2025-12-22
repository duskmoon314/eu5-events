## [flavor_pol.28] 克拉科夫大学与思想发展

**时间范围**：1400.6.1 - 1460.6.1（每月 1% 概率触发）

**触发条件**：
- 拥有克拉科夫地区（`location:krakow`）。
- 克拉科夫地区已建造大学建筑（`has_building = building_type:university`）。

**关键效果**：
- **选项 A** (`flavor_pol.28.a`)：
  - 减少大量金钱（`change_gold_effect = { scale = -4 }`）。
  - 社会价值观向“创新”方向大幅移动（`societal_value_large_move_to_right`）。
  - 获得大量研究进度（`research_progress_severe_bonus`）。

- **选项 B** (`flavor_pol.28.b`)：
  - 社会价值观向“传统”方向移动（`societal_value_move_to_left`）。
  - 损失少量威望（`prestige_mild_penalty`）。

**背景介绍**：
该事件反映了15世纪早期波兰克拉科夫大学（雅盖隆大学）作为学术中心的发展。大学不仅是教育机构，也是新思想、科学和人文主义传播的温床，对波兰乃至整个中欧的文化与知识进步产生了深远影响。事件模拟了统治者对高等教育和学术发展的不同态度及其带来的长期后果。

**完整事件代码**：
```plaintext
flavor_pol.28 = { #Collegium Maius & the Growth of Thought
	title = flavor_pol.28.title
	desc = flavor_pol.28.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		from = 1400.6.1
		to = 1460.6.1
		monthly_chance = 1
	}
	trigger = {
		owns = location:krakow
		location:krakow = { has_building = building_type:university }
	}
	illustration_tags = {
		10 = exterior
		10 = happy
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:krakow = { save_scope_as = target_location }
	}

	option = {
		name = flavor_pol.28.a

		change_gold_effect = { scale = -4 }
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_large_move_to_right
		}
		add_research_progress = research_progress_severe_bonus
	}

	option = {
		name = flavor_pol.28.b

		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
		add_prestige = prestige_mild_penalty
	}
}
```