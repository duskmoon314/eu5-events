## [flavor_lit.45] 立陶宛法典编纂

### 时间范围
1520.1.1 - 1600.1.1 (每月 3% 概率)

### 触发条件
- 国家已启用政策 `lit_casimir_code_policy`
- 国家已拥有进步 `statutes_of_lithuania`

### 关键效果
**选项 A**
- 添加政策 `policy:statutes_of_lithuania_policy`
- 政府权力：`government_power_extreme_penalty`
- 稳定度：`stability_mild_penalty`

**选项 B**
- 改变社会价值观：`centralization_vs_decentralization` 向 `societal_value_move_to_right` 移动
- 增加 `estate_type:nobles_estate` 的满意度：`estate_satisfaction_mild_bonus`

### 背景介绍
在16世纪，立陶宛大公国着手编纂和颁布一系列法典，旨在统一和规范其广阔领土内的法律体系。这一进程反映了国家治理的现代化努力，试图在加强中央集权与安抚地方贵族势力之间寻求平衡。法典的制定不仅涉及法律条文的整理，更关乎国家权力结构的调整与社会契约的重塑。

### 完整事件代码
```txt
flavor_lit.45 = {
	type = country_event
	title = flavor_lit.45.title
	desc = flavor_lit.45.desc

	dynamic_historical_event = {
		tag = LIT
		from = 1520.1.1
		to = 1600.1.1
		monthly_chance = 3
	}

	fire_only_once = yes

	trigger = {
		has_policy = lit_casimir_code_policy
		has_advance = statutes_of_lithuania
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_lit.45.a

		add_policy = policy:statutes_of_lithuania_policy

		add_government_power = government_power_extreme_penalty
		add_stability = stability_mild_penalty
	}

	option = {
		name = flavor_lit.45.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
	}
}
```