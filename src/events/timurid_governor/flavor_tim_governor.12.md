## [flavor_tim_governor.12] 帖木儿总督事件

**时间范围**：无明确起止日期（事件由触发条件决定，无固定 `from` 和 `to` 限制）。事件触发概率未指定 `monthly_chance`。

**触发条件**：
- 国家已实施政府改革：`soyurghal_governor_effective_governor_reform`
- 当前统治者的总能力值低于 70

**关键效果**：
- **选项 A** (`flavor_tim_governor.12.a`)：
  - 在首都所在区域（`target_area`）内，所有由本国拥有的省份：
    - 降低繁荣度（`prosperity_weak_penalty`）
    - 降低所有本国人口的人口满意度（`pop_satisfaction_mild_penalty`）

- **选项 B** (`flavor_tim_governor.12.b`)：
  - 减少国库资金（减少当前资金的 50%）
  - 降低国家稳定度（`stability_mild_penalty`）

**背景介绍**：
此事件模拟了帖木儿帝国（或采用其特定总督改革的国家）在任命了一位能力不足的统治者后，可能面临的地方治理危机。当一位总能力低下的君主在位时，地方行政效率下降，可能导致首都区域经济衰退、民众不满，或迫使中央财政进行紧急补贴以维持稳定，反映了中世纪帝国官僚体系对君主个人能力的依赖及其治理短板。

**完整事件代码**：
```pdx
flavor_tim_governor.12 = {
	type = country_event
	title = flavor_tim_governor.12.title
	desc = flavor_tim_governor.12.desc

	trigger = {
		has_reform = government_reform:soyurghal_governor_effective_governor_reform

		ruler ?= {
			total_abilities < 70
		}
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		capital.area = {
			save_scope_as = target_area
		}

		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_tim_governor.12.a

		custom_tooltip = {
			text = timurid_governor_decrease_prosperity_and_satisfaction_in_area_tt
			scope:target_area = {
				every_location_in_area = {
					limit = {
						owner ?= root
					}
					change_prosperity = prosperity_weak_penalty

					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_mild_penalty
					}
				}
			}
		}
	}

	option = {
		name = flavor_tim_governor.12.b

		change_gold_effect = { scale = -0.5 }

		add_stability = stability_mild_penalty
	}
}
```