## [flavor_chi.67] 宦官权力过盛

**时间范围**  
无明确起止日期（事件为条件触发型，无 `from` 和 `to` 字段）

**触发条件**  
- 国家拥有宦官（`has_eunuchs = yes`）
- 宦官权力修正值大于等于 1.5（`modifier:eunuch_power >= 1.5`）

**关键效果**  
- **选项 A**（`flavor_chi.67.a`）：
  - 降低大量稳定度（`add_stability = stability_severe_penalty`）
  - 添加国家修正 `chi_eunuch_purges`，持续 30 年（`add_country_modifier`）
- **选项 B**（`flavor_chi.67.b`）：
  - 降低大量威望（`add_prestige = prestige_severe_penalty`）

**背景介绍**  
在明朝等拥有宦官制度的王朝中，宦官权力过度膨胀常导致朝政混乱。当宦官势力达到一定程度时，君主面临两难选择：要么采取强硬手段清洗宦官势力，虽能削弱其影响但会引发政局动荡；要么暂时妥协，虽维持表面稳定却会损害君主威望与朝廷威信。

**完整事件代码**  
```plaintext
flavor_chi.67 = {
	type = country_event
	title = flavor_chi.67.title
	desc = flavor_chi.67.desc

	illustration_tags = {
		10 = interior
		10 = angry
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		has_eunuchs = yes
		modifier:eunuch_power >= 1.5
	}

	option = {
		name = flavor_chi.67.a

		add_stability = stability_severe_penalty
		add_country_modifier = {
			mode = add_and_extend
			modifier = chi_eunuch_purges
			years = 30
		}
	}

	option = {
		name = flavor_chi.67.b

		add_prestige = prestige_severe_penalty
	}
}
```