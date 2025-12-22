## [flavor_cas.2203] 伊比利亚联姻 - 婚姻请求被拒

**时间范围**  
事件为一次性触发事件，无具体时间范围。

**触发条件**  
事件为一次性触发事件，无具体触发条件。

**关键效果**  
- **选项**：`flavor_cas.2203.a`  
  - 效果：与目标国家互相添加观点修正 `CAS_rejected_royal_marriage`（卡斯提尔拒绝王室婚姻）

**背景介绍**  
该事件模拟了历史上卡斯提尔王室向另一国家提出联姻请求但遭到拒绝的情景。在15世纪的伊比利亚半岛，王室联姻是巩固权力、扩大影响力的重要外交手段。当联姻请求被拒绝时，两国关系通常会因此恶化，可能影响后续的外交互动与地区政治格局。

**完整事件代码**
```txt
flavor_cas.2203 = { #The Iberian Wedding - Marriage Request Declined
	fire_only_once = yes
	title = flavor_cas.2203.title
	desc = flavor_cas.2203.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = interior
	}

	option = {
		name = flavor_cas.2203.a
		show_as_tooltip = {
			add_opinion_mutual_effect = {
				modifier = CAS_rejected_royal_marriage
				target = scope:target_country
			}
		}
	}
}
```