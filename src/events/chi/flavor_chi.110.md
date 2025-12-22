## flavor_chi.110 杰出人才与贵族压力

**时间范围**：无明确起止日期（`from`/`to`未定义），事件持续有效。
**触发概率**：无明确每月概率（`monthly_chance`未定义）。

### 触发条件
- 国家主流文化属于 **中华文化组** (`culture_group:chinese_group`)。
- 国家内至少存在一名 **行政能力（ADM）不低于 80** 的人物。

### 关键效果
**选项 A：安抚贵族**
- **AI倾向**：基础权重为1。若 **政府权力低于 25**，权重乘4。
- **效果**：
  - 对随机选中的非王室地产（`target_estate`）施加 **轻微不满惩罚** (`estate_satisfaction_mild_penalty`)。
  - 获得 **巨额政府权力加成** (`government_power_severe_bonus`)。

**选项 B：提拔人才**
- **AI倾向**：基础权重为1。
  - 若 **稳定度低于 50**，权重乘2。
  - 若 **稳定度低于 25**，权重再乘2（与上一条叠加）。
- **效果**：
  - 获得 **轻微稳定度加成** (`stability_mild_bonus`)。

### 背景介绍
在中华文化圈的国家治理中，杰出行政人才的涌现常伴随着复杂的政治博弈。当一位能力超群的人物崭露头角时，既可能成为国家改革的利器，也可能触动现有权力结构，尤其是贵族阶层的利益。统治者面临抉择：是压制人才以安抚贵族，维持表面和谐并集中权力；还是力排众议提拔贤能，以巩固国家稳定，但可能引发统治集团内部的不满。

### 完整事件代码
```pdx
flavor_chi.110 = {
	type = country_event
	title = flavor_chi.110.title
	desc = flavor_chi.110.desc

	trigger = {
		culture = {
			has_culture_group = culture_group:chinese_group
		}
		any_character = {
			adm >= 80
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_character = {
			limit = {
				adm >= 80
			}
			weight = {
				factor = 1
				modifier = {
					factor = {
						value = adm
						subtract = 80
					}
				}
			}
			save_scope_as = target_character
		}
		random_estate = {
			limit = {
				NOT = { estate_type = estate_type:crown_estate }
			}
			save_scope_as = target_estate
		}
	}

	option = {
		name = flavor_chi.110.a

		ai_chance = {
			factor = 1
			modifier = {
				factor = 4
				government_power < 25
			}
		}

		add_estate_satisfaction = {
			type = scope:target_estate.estate_type
			value = estate_satisfaction_mild_penalty
		}
		add_government_power = government_power_severe_bonus
	}

	option = {
		name = flavor_chi.110.b

		ai_chance = {
			factor = 1
			modifier = {
				factor = 2
				stability < 50
			}
			modifier = {
				factor = 2
				stability < 25
			}
		}

		add_stability = stability_mild_bonus
	}
}
```