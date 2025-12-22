## [flavor_tur.25] 阿尔及利亚起义

**时间范围**：1700.1.1-1850.1.1，每月 5% 概率触发

**触发条件**：
- 国家中阿尔及利亚文化（`culture:algerian`）的人口比例大于0。
- 拥有至少一个位于阿尔及尔地区（`area:algiers_area`）且主流文化为阿尔及利亚文化（`culture:algerian`）的省份。

**关键效果**：
- **选项 A** (`flavor_tur.25.a`)：
  - 触发自定义提示文本 `algiers_uprising`。
  - 对阿尔及尔地区（`area:algiers_area`）内所有由本国拥有、且文化为阿尔及利亚文化（`culture:algerian`）的人口（`pop`），施加“民众满意度终极惩罚”（`pop_satisfaction_ultimate_penalty`）。

- **选项 B** (`flavor_tur.25.b`)：
  - 使社会价值观“中央集权 vs 地方分权”（`centralization_vs_decentralization`）向“右”（分权方向）发生小幅移动（`societal_value_minor_move_to_right`）。
  - 减少国家财富，效果规模为 -10（`scale = -10`）。

**背景介绍**：
此事件模拟了奥斯曼帝国（TUR）在18至19世纪对其阿尔及尔地区统治的潜在挑战。随着阿尔及利亚本土文化认同的增强，帝国中央政府的控制力在该地区面临考验。事件反映了帝国在维持边疆稳定时，需要在严厉镇压地方反抗与通过财政让步和权力下放进行安抚之间做出抉择。

**完整事件代码**：
```pdx
flavor_tur.25 = {
	type = country_event
	title = flavor_tur.25.title
	desc = flavor_tur.25.desc

	historical_info = flavor_tur.25.historical_info


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1700.1.1
		to = 1850.1.1
		monthly_chance = 5
	}


	trigger = {
		"culture_percentage_in_country(culture:algerian)" > 0
		any_owned_location = {
			area = area:algiers_area
			dominant_culture = culture:algerian
		}
	}

	option = {
		name = flavor_tur.25.a
		custom_tooltip = {
			text = algiers_uprising
			every_owned_location = {
				limit = {
					area = area:algiers_area
				}
				every_pop = {
					limit = {
						owner = root
						culture = culture:algerian
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
				}
			}
		}
	}

	option = {
		name = flavor_tur.25.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_minor_move_to_right
		}

		change_gold_effect = { scale = -10 }
	}
}
```