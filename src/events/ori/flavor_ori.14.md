## [flavor_ori.14] 奥里萨贵族不满

### 时间范围
- **事件周期**：1337.1.1 - 1821.1.1
- **触发概率**：每月 1% 概率

### 触发条件
- 国家标签为 **ORI**（奥里萨）
- 当前统治者满足以下所有属性条件：
  - 行政能力（adm）≤ 20
  - 外交能力（dip）≤ 20
  - 军事能力（mil）≤ 20

### 关键效果
**选项 A**：
- 触发条件：`estate_power(estate_type:crown_estate)` > 0.3（即王室地产权力占比超过 30%）
- 效果：
  - 国家稳定性大幅下降（`add_stability = stability_extreme_penalty`）
  - 所有贵族阶层（pop_type:nobles）满意度轻微下降（`add_pop_satisfaction = pop_satisfaction_mild_penalty`）

**选项 B**：
- 触发条件：`estate_power(estate_type:crown_estate)` ≤ 0.3（即王室地产权力占比不超过 30%）
- 效果：
  - 国家稳定性轻微下降（`add_stability = stability_mild_penalty`）

### 背景介绍
在奥里萨王国，统治者的能力直接影响着国家的稳定与贵族阶层的忠诚。当一位行政、外交和军事能力均显平庸的君主在位时，王室与贵族之间的权力平衡变得尤为敏感。若王室地产的权力过于集中，可能引发贵族阶层的普遍不满，进而威胁国家稳定；反之，若王室权力相对受限，不满情绪则可能较为缓和，但仍会对统治造成一定冲击。这一事件反映了中世纪至近代南亚地区君主与地方贵族之间微妙的权力博弈。

### 完整事件代码
```plaintext
flavor_ori.14 = {
	type = country_event
	title = flavor_ori.14.title
	desc = flavor_ori.14.desc

	dynamic_historical_event = {
		tag = ORI
		from = 1337.1.1
		to = 1821.1.1
		monthly_chance = 1
	}

	fire_only_once = yes

	trigger = {
		ruler ?= {
			adm <= 20
			dip <= 20
			mil <= 20
		}
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ori.14.a

		trigger = {
			"estate_power(estate_type:crown_estate)" > 0.3
		}

		add_stability = stability_extreme_penalty

		custom_tooltip = {
			text = ori_nobles_lose_20_satisfaction
			every_owned_location = {
				limit = {
					any_pop = {
						pop_type = pop_type:nobles
					}
				}
				every_pop = {
					limit = {
						owner = root
						pop_type = pop_type:nobles
					}
					add_pop_satisfaction = pop_satisfaction_mild_penalty
				}
			}
		}
	}

	option = {
		name = flavor_ori.14.b

		trigger = {
			"estate_power(estate_type:crown_estate)" <= 0.3
		}

		add_stability = stability_mild_penalty
	}
}
```