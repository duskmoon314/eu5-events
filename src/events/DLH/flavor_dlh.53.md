## [flavor_dlh.53] 疯狂苏丹的宫廷阴谋

**时间范围**  
事件无明确 `from` 和 `to` 日期限制，触发概率未指定 `monthly_chance`。

**触发条件**  
- 内阁中至少有一位内阁成员（`any_cabinet_character` 数量 ≥ 1）。
- 统治者（`ruler`）**不**拥有变量 `dlh_mad_sultan_events`。

**关键效果**  
- **选项 A (flavor_dlh.53.a)**  
  - AI 选择权重：基础权重为 1，但若政府权力（`government_power`）≤ 50，权重降为 0（即 AI 不会选择此选项）。
  - 将随机选中的内阁成员（`target_character`）移出内阁。
  - 为该成员添加人物修正 `banned_from_cabinet`（替换现有修正）。
  - 根据该成员所属阶层类型，降低该阶层的阶层满意度（`estate_satisfaction_mild_penalty`）。

- **选项 B (flavor_dlh.53.b)**  
  - AI 选择权重：基础权重为 1，但若政府权力（`government_power`）> 50，权重降为 0（即 AI 不会选择此选项）。
  - 扣除大量政府权力（`government_power_extreme_penalty`）。

**背景介绍**  
一位被后世称为“疯狂苏丹”的统治者，其反复无常的性情与决策时常在宫廷内部引发动荡。此事件模拟了苏丹因猜忌或一时冲动，针对其内阁成员所采取的两难抉择：是直接驱逐一位重臣以平息君主的怒火，还是为了维持表面稳定而付出巨大的政治代价。

**完整事件代码**
```pdx
flavor_dlh.53 = {
	type = country_event
	title = flavor_dlh.53.title
	desc = flavor_dlh.53.desc

	trigger = {
		any_cabinet_character = {
			count >= 1
		}
		ruler ?= { has_variable = dlh_mad_sultan_events }
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_cabinet_character = {
			save_scope_as = target_character
		}
		ruler = {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_dlh.53.a
		
		ai_chance = {
			factor = 1
			modifier = {
				factor = 0
				government_power <= 50
			}
		}

		remove_from_cabinet = scope:target_character
		scope:target_character = {
			add_character_modifier = {
				mode = replace
				modifier = banned_from_cabinet
			}
		}
		add_estate_satisfaction = {
			type = scope:target_character.estate_type
			value = estate_satisfaction_mild_penalty
		}
	}

	option = {
		name = flavor_dlh.53.b

		ai_chance = {
			factor = 1
			modifier = {
				factor = 0
				government_power > 50
			}
		}

		add_government_power = government_power_extreme_penalty
	}
}
```