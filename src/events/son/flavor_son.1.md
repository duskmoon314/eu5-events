## flavor_son.1 桑海帝国的宗教与统治

**时间范围**：1337.1.1 - 1500.6.1（每月 10% 概率触发）

**触发条件**：
- 国家拥有廷巴克图（Timbuktu）地区。
- 国家宗教属于穆斯林宗教组。
- 国家的社会价值观中，“神秘主义 vs 法学”倾向小于0（即偏向神秘主义）。
- 廷巴克图地区不是本国的核心领土。

**关键效果**：
- **选项 A** (`flavor_son.1.a`)：
  - 降低教士阶层满意度（`estate_satisfaction_extreme_penalty`）。
  - 使社会价值观“个人主义 vs 集体主义”小幅向左移动（偏向个人主义）。

- **选项 B** (`flavor_son.1.b`)：
  - 轻微提高教士阶层满意度（`estate_satisfaction_mild_bonus`）。
  - 使社会价值观“精神主义 vs 人文主义”向左移动（偏向精神主义）。
  - 使社会价值观“个人主义 vs 集体主义”向右移动（偏向集体主义）。

**背景介绍**：
此事件模拟了14至15世纪桑海帝国（SON）在控制西非重要城市廷巴克图时面临的统治挑战。廷巴克图不仅是贸易中心，也是伊斯兰学术和宗教的重要枢纽。当桑海帝国的统治者偏向神秘主义，且未能将廷巴克图完全整合为核心领土时，可能会面临来自当地宗教精英（教士阶层）的压力，需要在安抚宗教势力与调整国家治理理念之间做出抉择。

**完整事件代码**：
```plaintext
flavor_son.1 = {
	type = country_event
	title = flavor_son.1.title
	desc = flavor_son.1.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SON
		from = 1337.1.1
		to = 1500.6.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	trigger = {
		owns = location:timbuktu
		religion.group = religion_group:muslim
		societal_value:mysticism_vs_jurisprudence < 0
		location:timbuktu = {
			NOT = {
				is_core_of = c:SON
			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }

		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_son.1.a
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }
		change_societal_value = { type = individualism_vs_communalism value = societal_value_minor_move_to_left }
	}
	option = {
		name = flavor_son.1.b
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_move_to_left }
		change_societal_value = { type = individualism_vs_communalism value = societal_value_move_to_right }
	}
}
```