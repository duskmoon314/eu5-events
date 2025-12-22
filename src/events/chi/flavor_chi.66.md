## [flavor_chi.66] 宦官权力斗争

**时间范围**  
无明确起止日期（`from`/`to`未定义），事件在满足触发条件后持续有效。

**触发条件**  
- 国家拥有宦官阶层（`has_eunuchs = yes`）。
- 国家当前拥有统治者（`has_ruler = yes`）。
- 国家当前拥有“宦官权力”修正值（`modifier:eunuch_power`），且该值大于或等于 -0.25。

**关键效果**  
- **选项 A (flavor_chi.66.a)**：  
  为国家添加并延长修正项 `chi_reverse_eunuch_powers`，持续 25 年。

- **选项 B (flavor_chi.66.b)**：  
  为国家增加少量正统性（`add_legitimacy = legitimacy_mild_bonus`）。

**背景介绍**  
在明朝等拥有庞大宦官体系的帝国中，宦官阶层常深度介入宫廷政治与行政事务。当宦官权力积累到一定程度时，他们与文官集团或皇权之间极易发生冲突。此事件模拟了统治者或朝廷在面对宦官势力膨胀时，可能采取的两种不同应对策略：一是直接采取措施限制和削弱宦官权力；二是通过安抚或妥协，暂时稳定局面以换取统治合法性的巩固。

**完整事件代码**
```pdx
flavor_chi.66 = {
	type = country_event
	title = flavor_chi.66.title
	desc = flavor_chi.66.desc

	illustration_tags = {
		10 = interior
		10 = angry
	}

	trigger = {
		has_eunuchs = yes
		has_ruler = yes
		modifier:eunuch_power >= -0.25
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_chi.66.a

		add_country_modifier = {
			mode = add_and_extend
			modifier = chi_reverse_eunuch_powers
			years = 25
		}
	}

	option = {
		name = flavor_chi.66.b

		add_legitimacy = legitimacy_mild_bonus
	}
}
```