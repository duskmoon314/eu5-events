## [flavor_chi.68] 宦官专权

**时间范围**  
无明确起止日期（动态事件），满足条件时每月触发概率未指定（`monthly_chance` 未定义）

**触发条件**  
- 国家拥有宦官制度（`has_eunuchs = yes`）
- 宦官势力修正值大于等于 2（`modifier:eunuch_power >= 2`）
- 国家当前拥有统治者（`has_ruler = yes`）

**关键效果**  
- **选项 A（flavor_chi.68.a）**  
  为国家添加修正项 `chi_powerful_eunuch`，持续 30 年（替换现有同名修正）

- **选项 B（flavor_chi.68.b）**  
  - 国家稳定性大幅下降（`add_stability = stability_extreme_penalty`）
  - 宦官角色被监禁 10 年（`scope:eunuch` 执行 `imprison_character_effect`）

**背景介绍**  
在明朝等拥有宦官制度的王朝中，当宦官势力过度膨胀时，常出现宦官干预朝政、把持权柄的局面。此事件模拟了统治者面临宦官专权时的两难抉择：要么容忍其继续掌权，要么采取强硬手段镇压但可能引发朝局动荡。

**完整事件代码**  
```pdx
flavor_chi.68 = {
	type = country_event
	title = flavor_chi.68.title
	desc = flavor_chi.68.desc

	illustration_tags = {
		10 = interior
		10 = angry
	}

	trigger = {
		has_eunuchs = yes
		modifier:eunuch_power >= 2
		has_ruler = yes
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character
		}

		create_or_target_eunuch_character = yes
	}

	option = {
		name = flavor_chi.68.a

		add_country_modifier = {
			mode = replace
			modifier = chi_powerful_eunuch
			years = 30
		}
	}

	option = {
		name = flavor_chi.68.b

		add_stability = stability_extreme_penalty
		scope:eunuch = {
			imprison_character_effect = {
				years = 10
			}
		}
	}
}
```