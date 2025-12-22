## flavor_eng.78 金雀花王朝的宗教抉择

**时间范围**：1390.1.1 - 1425.1.1（每月 10% 概率）

**触发条件**：
- 国家标签为 `ENG` 或 `GBR`。
- 国家拥有统治者。
- 统治者的王朝为 `plantagenet_dynasty`（金雀花王朝）。
- 国家已拥有变量 `epiphnany_prequel_event_triggered`。

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_eng.78.a`
  - 效果：`clergy_estate`（神职人员阶层）的阶层满意度减少 `estate_satisfaction_severe_penalty`（严重惩罚）。
  - 隐藏效果：静默触发事件 `flavor_eng.79`。
- **选项 B**：
  - 名称：`flavor_eng.78.b`
  - 效果：`clergy_estate`（神职人员阶层）的阶层满意度增加 `estate_satisfaction_severe_bonus`（严重奖励）。
  - 隐藏效果：静默触发事件 `flavor_eng.80`。

**背景介绍**：
在14世纪末至15世纪初，英格兰的金雀花王朝统治者面临与国内神职人员阶层关系的重大抉择。这一时期，教会与国家的关系紧张，王权与教权在税收、司法和影响力上持续博弈。统治者的决策将直接影响王权与教会势力的平衡，并可能引发后续一系列政治与宗教事件。

**完整事件代码**：
```pdx
flavor_eng.78 = {
	type = country_event

	title = flavor_eng.78.title
	desc = flavor_eng.78.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1390.1.1
		to = 1425.1.1
		monthly_chance = 10
	}

	trigger = {
		has_ruler = yes
		ruler = {
			has_dynasty = yes
		}
		ruler.dynasty = dynasty:plantagenet_dynasty
		has_variable = epiphnany_prequel_event_triggered
	}

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:windsor = { save_scope_as = target_location }

	}

	option = {
		name = flavor_eng.78.a
		historical_option = yes

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_penalty
		}

		hidden_effect = { trigger_event_silently = flavor_eng.79 }


	}

	option = {
		name = flavor_eng.78.b

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		hidden_effect = { trigger_event_silently = flavor_eng.80 }

	}

	historical_info = flavor_eng.78.historical_info

}
```