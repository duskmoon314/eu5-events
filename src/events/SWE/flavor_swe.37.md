## flavor_swe.37 自由时代终结

**时间范围**：1770.1.1 - 1775.1.1（每月 10% 概率）

**触发条件**：
- 国家已采用政府改革：`swe_age_of_freedom`（自由时代）
- 国家拥有君主
- 国家不是附庸国
- 政府类型为君主制

**关键效果**：
- **选项 A (历史选项)**：
  - 移除政府改革：`swe_age_of_freedom`
  - 获得大量正统性加成 (`legitimacy_severe_bonus`)
  - 获得大量威望加成 (`prestige_severe_bonus`)
- **选项 B**：
  - 获得少量稳定度加成 (`stability_mild_bonus`)

**背景介绍**：
此事件标志着瑞典历史上著名的“自由时代”（Age of Freedom）的终结。该时期始于1718年查理十二世去世后，议会权力增强，君主权力受到限制。到18世纪70年代，随着国内外形势变化，特别是古斯塔夫三世于1772年发动不流血政变，恢复了王权，结束了持续半个多世纪的议会主导时期。该事件反映了瑞典从议会制向更集权的君主制过渡的关键节点。

**完整事件代码**：
```pdx
flavor_swe.37 = {
	type = country_event
	title = flavor_swe.37.title
	desc = flavor_swe.37.desc
	historical_info = flavor_swe.37.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1770.1.1
		to = 1775.1.1
		monthly_chance = 10
	}

	trigger = {
		has_reform = government_reform:swe_age_of_freedom
		has_ruler = yes
		is_subject = no
		government_type = government_type:monarchy
	}
	
	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_swe.37.a
		historical_option = yes
		remove_reform = government_reform:swe_age_of_freedom
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_severe_bonus
	}
	option = {
		name = flavor_swe.37.b
		add_stability = stability_mild_bonus
	}
}
```