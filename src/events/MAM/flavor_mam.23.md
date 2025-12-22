## [flavor_mam.23] 开罗的学术繁荣

**时间范围**：1330.1.1 - 1375.1.1（每月 2% 概率）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 国家未处于破产状态（`is_during_bankruptcy = no`）。
- 省份开罗（`location:cairo`）：
  - 所有者为当前国家（`owner = root`）。
  - 拥有建筑“马德拉萨”（`has_building = building_type:madrasa`）。
  - 拥有建筑“神庙”（`has_building = building_type:temple`）。

**关键效果**：
- **选项 A**（`name = flavor_mam.23.a`）：
  - 社会价值观改变：神秘主义与法学（`mysticism_vs_jurisprudence`）向“法学”方向轻微移动（`societal_value_tiny_move_to_right`）。
  - 获得少量研究进度加成（`add_research_progress = research_progress_mild_bonus`）。

**背景介绍**：
在14世纪，马穆鲁克苏丹国统治下的开罗不仅是政治中心，也是伊斯兰世界的学术与文化重镇。城市内建立的众多马德拉萨（伊斯兰学校）和宗教建筑，吸引了来自各地的学者、神学家和法学家。当国家处于和平与稳定时期，这些机构的协同作用可能催生出一段学术繁荣期，促进法学研究、神学辩论和知识进步，从而巩固马穆鲁克政权在伊斯兰学术领域的领导地位。

**完整事件代码**：
```pdx
flavor_mam.23 = {
	type = country_event
	title = flavor_mam.23.title
	desc = flavor_mam.23.desc
	historical_info = flavor_mam.23.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = MAM
		from = 1330.1.1
		to = 1375.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = exterior
		10 = happy
	}

	trigger = {
		at_war = no
		is_during_bankruptcy = no
		location:cairo = {
			owner = root
			has_building = building_type:madrasa
			has_building = building_type:temple
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:cairo = {
			save_scope_as = target_location
		}
		ruler_or_regent ?= { save_scope_as = target_character }
	}

	option = {
		name = flavor_mam.23.a

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
		add_research_progress = research_progress_mild_bonus
	}
}
```