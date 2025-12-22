## flavor_boh.10 波希米亚宗教事件

**时间范围**  
无明确 `from` 和 `to` 日期，事件触发概率未指定 `monthly_chance`。

**触发条件**  
事件为 `country_event`（国家事件），具体触发条件未在代码中明确列出，需依赖外部脚本或条件。

**关键效果**  
- **选项 A**（`flavor_boh.10.a`）：  
  - 效果：`add_prestige = prestige_weak_penalty`（增加声望，具体为“弱惩罚”级别的声望修正）

**背景介绍**  
此事件涉及波希米亚地区宗教阶层（教士阶层）的内部动态。事件插画标签包含“愤怒”与“内部”元素，暗示可能反映了宗教阶层的不满或内部冲突，导致统治者声望受到轻微影响。

**完整事件代码**
```pdx
flavor_boh.10 = {
	type = country_event
	title = flavor_boh.10.title
	desc = flavor_boh.10.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= { save_scope_as = target_character }
	}

	option = {
		name = flavor_boh.10.a
		add_prestige = prestige_weak_penalty
	}
}
```