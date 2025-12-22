## flavor_por.8 巴西总督区设立

**时间范围**：1500.1.1 - 1600.1.1，每月 2% 概率触发

**触发条件**：
- 拥有至少一个殖民领类型（`colonial_nation`）的附庸国。
- 该附庸国的首都位于巴西地区（`region:brazil_region`）。
- 已研发“殖民政策”科技（`has_advance = colonial_policy_advance`）。
- 已启用“葡萄牙殖民船长”政策（`has_policy = portuguese_colonial_captains`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 解锁并启用“葡萄牙总督区”政策（`policy:portuguese_governorate_general`）。
  - 社会价值观“中央集权 vs 地方分权”小幅向左移动（即向中央集权方向移动）。
  - 获得少量威望（`prestige_mild_bonus`）。
- **选项 B**：
  - 社会价值观“中央集权 vs 地方分权”小幅向右移动（即向地方分权方向移动）。
  - 获得少量正统性（`legitimacy_mild_bonus`）。

**背景介绍**：
随着葡萄牙在巴西地区的殖民活动深入，原有的“殖民船长”管理体系逐渐难以应对日益增长的行政与防御需求。为了加强对这片富饶殖民地的控制、协调资源开发并巩固王室权威，葡萄牙王室考虑设立一个更高级别的、中央集权的行政机构——巴西总督区。这一事件反映了葡萄牙帝国在16世纪对其海外殖民地管理模式的重大调整。

**完整事件代码**：
```eu5
flavor_por.8 = {  #Governorate General of Brazil
	type = country_event
	title = flavor_por.8.title
	desc = flavor_por.8.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POR
		from = 1500.1.1
		to = 1600.1.1
		monthly_chance = 2
	}

	trigger = {
		any_subject = {
			is_subject_type = colonial_nation
			capital.region = region:brazil_region
		}
		has_advance = colonial_policy_advance
		has_policy = portuguese_colonial_captains
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_por.8.a
		historical_option = yes
		unlock_policy_effect = { type = portuguese_governorate_general }
		add_policy = policy:portuguese_governorate_general
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
		add_prestige = prestige_mild_bonus
	}

	option = {
		name = flavor_por.8.b
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_right }
		add_legitimacy = legitimacy_mild_bonus
	}
	historical_info = flavor_por.8.historical_info
}
```