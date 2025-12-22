## [flavor_eng.229] 塞缪尔·佩皮斯日记出版

**时间范围**：1795年1月1日 - 1820年1月1日（每月 5% 概率）

**触发条件**：
- 国家拥有变量 `samuel_pepys_diary_entries`。
- 变量 `samuel_pepys_diary_entries` 的值大于 0。

**关键效果**：
- **选项 A (历史选项)**：
  - 根据变量 `samuel_pepys_diary_entries` 的不同值，为所属文化添加不同强度的文化传统与文化影响力增益：
    - 值为 1：添加 `cultural_tradition_mild_bonus`。
    - 值为 2：添加 `cultural_tradition_mild_bonus` 与 `cultural_influence_weak_bonus`。
    - 值为 3：添加 `cultural_tradition_mild_bonus` 与 `cultural_influence_mild_bonus`。
    - 值为 4：添加 `cultural_tradition_severe_bonus` 与 `cultural_influence_mild_bonus`。
- **选项 B**：
  - 改变社会价值观：使 `belligerent_vs_conciliatory`（好战 vs 和解）向右侧（即更倾向于“好战”方向）移动。

**背景介绍**：
该事件模拟了塞缪尔·佩皮斯日记在其逝世后被整理出版的历史过程。佩皮斯是17世纪英国海军部官员和议员，其日记以详实、生动的笔触记录了1660年至1669年间伦敦的生活、重大历史事件（如大瘟疫、伦敦大火）以及个人琐事，成为研究复辟时期英国社会极其珍贵的一手资料。日记的出版（19世纪初首次完整出版）极大地丰富了英国的文化遗产，提升了其文化传统与影响力。

**完整事件代码**：
```plaintext
flavor_eng.229 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.229.title
	desc = flavor_eng.229.desc

	dynamic_historical_event = {
		tag = ENG
		tag = GBR
		from = 1795.1.1
		to = 1820.1.1
		monthly_chance = 5
	}

	trigger = {

		has_variable = samuel_pepys_diary_entries

		var:samuel_pepys_diary_entries > 0

	}
	image = "gfx/interface/illustrations/institutions/printing_press.dds"
	immediate = {

		character:eng_samuel_pepys = {
			save_scope_as = samuel_pepys
		}

		root = { save_scope_as = target_root_country }

	}

	option = {
		name = flavor_eng.229.a
		historical_option = yes

		if = {
			limit = {
				var:samuel_pepys_diary_entries = 1
			}
			culture = {
				add_cultural_tradition = cultural_tradition_mild_bonus
			}
			custom_tooltip = flavor_eng.229.tt1
		}
		else_if = {
			limit = {
				var:samuel_pepys_diary_entries = 2
			}
			culture = {
				add_cultural_tradition = cultural_tradition_mild_bonus
				add_cultural_influence = cultural_influence_weak_bonus
			}
			custom_tooltip = flavor_eng.229.tt2
		}
		else_if = {
			limit = {
				var:samuel_pepys_diary_entries = 3
			}
			culture = {
				add_cultural_tradition = cultural_tradition_mild_bonus
				add_cultural_influence = cultural_influence_mild_bonus
			}
			custom_tooltip = flavor_eng.229.tt3
		}
		else_if = {
			limit = {
				var:samuel_pepys_diary_entries = 4
			}
			culture = {
				add_cultural_tradition = cultural_tradition_severe_bonus
				add_cultural_influence = cultural_influence_mild_bonus
			}
			custom_tooltip = flavor_eng.229.tt4
		}

	}

	option = {
		name = flavor_eng.229.b

		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_move_to_right
		}

	}

	historical_info = flavor_eng.229.historical_info

}
```