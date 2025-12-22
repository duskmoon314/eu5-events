## [flavor_pol_teu.7] 贵族不满

**时间范围**  
无明确时间范围（未指定 `from` 和 `to` 日期）

**触发概率**  
无明确触发概率（未指定 `monthly_chance`）

**触发条件**  
无明确触发条件（代码中未定义 `trigger` 字段）

**关键效果**  
- **选项 A**：`flavor_pol_teu.7.a`
  - 效果：`add_prestige = prestige_severe_penalty`（声望遭受严重惩罚）

**背景介绍**  
该事件描述了国家内部贵族阶层的不满情绪。事件发生时，贵族阶层（以贵族阶层插画为背景）对国家表达了强烈的不满（插画标签包含“愤怒”与“室内”元素），迫使统治者面临声望严重受损的后果。

**完整事件代码**
```txt
flavor_pol_teu.7 = {
	type = country_event
	title = flavor_pol_teu.7.title
	desc = flavor_pol_teu.7.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_pol_teu.7.a
		
		add_prestige = prestige_severe_penalty
	}
}
```