## flavor_tur.22 突尼斯人起义

**时间范围：** 1680.1.1 - 1837.1.1
**触发概率：** 每月 5% 概率

**触发条件：**
- 国家人口中，突尼斯文化 (`culture:tunisian`) 的占比大于 0。
- 国家拥有至少一个位于突尼斯地区 (`area:tunis_area`) 的省份，且该省份的主流文化是突尼斯文化。
- 国家已拥有科技 `a_reformation_janissaries_advance`。
- 国家的社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）大于等于 -50。
- 国家的社会价值观 `centralization_vs_decentralization` 小于 75。

**关键效果：**

- **选项 A (flavor_tur.22.a):**
  - 触发自定义提示文本 `tunisian_uprising`。
  - 效果：对于国家拥有的、位于突尼斯地区的每一个省份，该省份中所有由玩家国家 (`root`) 统治且文化为突尼斯文化的民众 (`pop`)，都将增加 `pop_satisfaction_ultimate_penalty` 的满意度。

- **选项 B (flavor_tur.22.b):**
  - 减少 3 倍规模的金币。
  - 使社会价值观 `centralization_vs_decentralization` 向“右”（即更倾向于中央集权方向）移动一个 `societal_value_large_move_to_right` 的量。
  - 增加 `prestige_mild_penalty` 的威望。

**背景介绍：**
此事件模拟了奥斯曼帝国统治下，突尼斯地区可能爆发的民众起义。在1680年至1837年间，随着帝国中央权威的起伏和地方势力的增长，突尼斯本土文化与奥斯曼统治之间的张力可能激化。事件触发条件反映了帝国对突尼斯地区的控制程度、当地文化构成以及帝国自身的军事与行政改革（如耶尼切里军团改革）状态。玩家面临的选择是：要么承受突尼斯民众普遍不满的后果，要么花费资源加强中央集权以压制地方分离倾向，但会损失部分威望。

**完整事件代码：**
```pdx
flavor_tur.22 = {
	type = country_event
	title = flavor_tur.22.title
	desc = flavor_tur.22.desc

	historical_info = flavor_tur.22.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1680.1.1
		to = 1837.1.1
		monthly_chance = 5
	}


	trigger = {
		"culture_percentage_in_country(culture:tunisian)" > 0
		any_owned_location = {
			area = area:tunis_area
			dominant_culture = culture:tunisian
		}

		has_advance = a_reformation_janissaries_advance

		societal_value:centralization_vs_decentralization >= -50

		NOT = {
			societal_value:centralization_vs_decentralization >= 75
		}
	}

	option = {
		name = flavor_tur.22.a
		custom_tooltip = {
			text = tunisian_uprising
			every_owned_location = {
				limit = {
					area = area:tunis_area
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:tunisian
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}
	}

	option = {
		name = flavor_tur.22.b

		change_gold_effect = { scale = -3 }

		change_societal_value = { type = centralization_vs_decentralization value = societal_value_large_move_to_right }

		add_prestige = prestige_mild_penalty
	}
}
```