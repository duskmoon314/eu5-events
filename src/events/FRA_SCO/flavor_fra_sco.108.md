## flavor_fra_sco.108 来自法国的支援抵达苏格兰

**时间范围**：无明确起止日期（事件仅触发一次）  
**触发概率**：无每月概率（`fire_only_once = yes`，满足条件后立即触发）

**触发条件**：
- 国家已拥有变量 `fra_expanded_support_to_sco`

**关键效果**：
- **选项**：`flavor_fra_sco.108.a`
  - 获得 500 金币
  - 添加国家修正 `fra_sco_expanded_support_for_david`，持续 60 个月（若已存在则叠加并延长持续时间）
  - 显示自定义提示 `sco_fra_court_education_of_david_II_tt`

**背景介绍**：  
该事件反映了百年战争期间法国与苏格兰之间的军事同盟关系。苏格兰国王大卫二世在英格兰入侵后面临困境，法国基于《科贝尔同盟》的约定，向苏格兰提供资金与物资支援，以共同对抗英格兰的扩张压力。事件体现了中世纪晚期欧洲国际同盟在军事与经济上的相互扶持。

**完整事件代码**：
```pdx
flavor_fra_sco.108 = { # Support arrives from France ## Scotland
	type = country_event
	title = flavor_fra_sco.108.title
	desc = flavor_fra_sco.108.desc

	fire_only_once = yes

	trigger = {
		has_variable = fra_expanded_support_to_sco
	}
	image = "gfx/interface/illustrations/institutions/banking.dds"

	option = {
		name = flavor_fra_sco.108.a
		ai_chance = {
			base = 1
		}
		show_as_tooltip = {
			add_gold = 500
			add_country_modifier = { modifier = fra_sco_expanded_support_for_david months = 60 mode = add_and_extend }
			custom_tooltip = sco_fra_court_education_of_david_II_tt
		}
	}
}
```