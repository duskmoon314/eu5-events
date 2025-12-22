## [flavor_chi.69] 宦官专权

**时间范围**  
事件无明确 `from` 和 `to` 日期限制，触发概率未指定（无 `monthly_chance` 字段）。

**触发条件**  
- 国家拥有宦官阶层（`has_eunuchs = yes`）
- 宦官势力强度达到或超过 2.5（`modifier:eunuch_power >= 2.5`）
- 国家当前拥有统治者（`has_ruler = yes`）
- 国家拥有“宦官势力强大”修正（`has_country_modifier = chi_powerful_eunuch`）
- 国家**未**拥有“宦官专权”修正（`NOT = { has_country_modifier = chi_eunuch_government }`）

**关键效果**  
- **选项 A**（`flavor_chi.69.a`）：
  - 为国家添加“宦官专权”修正（`modifier = chi_eunuch_government`），持续 **20 年**（`years = 20`），模式为叠加并延长（`mode = add_and_extend`）

**背景介绍**  
在特定历史时期，当宦官势力在宫廷中过度膨胀，其影响力可能超越常规的行政体系，甚至架空皇权，形成事实上的宦官专权局面。此事件模拟了宦官阶层权力达到顶峰后，正式接管或深度干预国家政务的历史情景。

**完整事件代码**
```pdx
flavor_chi.69 = {
	type = country_event
	title = flavor_chi.69.title
	desc = flavor_chi.69.desc

	illustration_tags = {
		10 = interior
		10 = regular
	}

	trigger = {
		has_eunuchs = yes
		modifier:eunuch_power >= 2.5
		has_ruler = yes
		has_country_modifier = chi_powerful_eunuch
		NOT = { has_country_modifier = chi_eunuch_government }
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_chi.69.a

		add_country_modifier = {
			mode = add_and_extend
			modifier = chi_eunuch_government
			years = 20
		}
	}
}
```