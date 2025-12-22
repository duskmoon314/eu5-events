## [flavor_nap.222] 错误得以纠正

**时间范围**  
事件为一次性触发（`fire_only_once = yes`），无具体 `from` 和 `to` 日期限制。

**触发条件**  
- 事件为一次性国家事件（`type = country_event`）。
- 事件触发时，立即执行以下操作：
  - 设置事件插画效果：前景与背景均为贵族阶层（`estate_type:nobles_estate`）。
  - 将国家 `PAP` 的统治者保存为作用域 `pope_scope`。

**关键效果**  
- **选项名称**：`flavor_nap.222.a`
- **核心效果**：
  1. 设置新统治者为角色 `hun_andras`（`set_new_ruler = character:hun_andras`）。
  2. 若存在国际组织（`union`），则对其每个成员在20天后静默触发事件 `flavor_nap.301`。
  3. 移除变量 `prince_consort_enraged_flag`。
  4. 为贵族阶层添加严重惩罚级别的阶层满意度（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }`）。
  5. 国家 `PAP` 对事件触发国添加“支持君主”意见修正（`add_opinion = { target = root modifier = opinion_supportive_monarch }`）。

**背景介绍**  
该事件描述了一场政治纠偏行动，涉及统治者的更迭与国际关系的调整。通过拥立新君 `hun_andras`，事件旨在平息贵族阶层的不满，并争取教廷（`PAP`）的支持，同时可能在国际组织中引发后续反响。

**完整事件代码**  
```plaintext
flavor_nap.222 = { #The Wrong is Righted
	type = country_event

	title = flavor_nap.222.title
	desc = flavor_nap.222.desc


	fire_only_once = yes
	
	illustration_tags = {
        10 = angry
        10 = interior
    }
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:PAP.ruler = {
			save_scope_as = pope_scope
		}
	}

	option = {
		name = flavor_nap.222.a
		set_new_ruler = character:hun_andras
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301  days = 20 }
			}
		}
		remove_variable = prince_consort_enraged_flag
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }

		c:PAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}
	}
}
```