## [flavor_tim_governor.11] 帖木儿总督事件

### 时间范围
- **事件触发时间**：无特定起始与结束日期（`from` 与 `to` 未定义）
- **触发概率**：无 `monthly_chance` 定义，触发依赖条件满足

### 触发条件
- 国家必须拥有政府改革：`soyurghal_governor_effective_governor_reform`
- 当前统治者需满足：`total_abilities > 125`

### 关键效果
**选项 A**：
- 增加首都所在区域（`target_area`）中所有由本国拥有的地点的繁荣度（`prosperity_weak_bonus`）
- 提升该区域所有本国人口的人口满意度（`pop_satisfaction_mild_bonus`）

**选项 B**：
- 直接增加国家稳定度（`stability_extreme_bonus`）

### 背景介绍
此事件反映了帖木儿帝国（或采用其总督改革的国家）中，一位能力出众的统治者（能力总值超过125）在有效治理体系下，对首都区域经济与社会稳定产生的积极影响。玩家可选择侧重于促进区域繁荣与民众满意度的长期治理策略，或直接强化国家稳定以应对即时挑战。

### 完整事件代码
```plaintext
flavor_tim_governor.11 = {
	type = country_event
	title = flavor_tim_governor.11.title
	desc = flavor_tim_governor.11.desc

	trigger = {
		has_reform = government_reform:soyurghal_governor_effective_governor_reform

		ruler ?= {
			total_abilities > 125
		}
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		ruler ?= {
			save_scope_as = target_character
		}

		capital.area = {
			save_scope_as = target_area
		}
	}

	option = {
		name = flavor_tim_governor.11.a

		custom_tooltip = {
			text = timurid_governor_increase_prosperity_and_satisfaction_tt
			scope:target_area = {
				every_location_in_area = {
					limit = {
						owner ?= root
					}
					change_prosperity = prosperity_weak_bonus
					every_pop = {
						limit = {
							owner = root
						}
						add_pop_satisfaction = pop_satisfaction_mild_bonus
					}
				}
			}
		}
	}

	option = {
		name = flavor_tim_governor.11.b

		add_stability = stability_extreme_bonus
	}
}
```