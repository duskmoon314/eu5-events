## [flavor_mch.15] 绿营军组建

**时间范围**：1337.1.1 - 1821.1.1（每月 10% 概率触发）

**触发条件**：
- 国家文化为 `culture:jurchen_culture`（女真文化）。
- 国家拥有变量 `chinese_banners`。
- 国家总人口中，属于 `culture_group:chinese_group`（中华文化组）的人口比例，换算为实际人口数后，至少达到 200 万。

**关键效果**：
- **选项 A (flavor_mch.15.a)**：
  - 获得少量陆军传统 (`army_tradition_weak_bonus`)。
  - 损失金钱（规模系数 -6）。
  - 解锁政策 `mch_green_standard_army`（绿营军）。
  - 立即启用政策 `policy:mch_green_standard_army`。
- **选项 B (flavor_mch.15.b)**：
  - 解锁政策 `mch_green_standard_army`（绿营军）。

**背景介绍**：
此事件模拟了由女真文化主导的政权（如后金/清朝）在统治区域内中华文化人口达到一定规模后，面临的军事制度选择。历史上，清朝入关后，为有效控制广大的汉地并补充八旗兵力的不足，组建了以汉人为主的“绿营军”，作为国家常备武装力量的重要组成部分。该事件反映了统治者如何整合被征服地区的人口以构建新的军事体系。

**完整事件代码**：
```pdx
flavor_mch.15 = {
	type = country_event
	title = flavor_mch.15.title
	desc = flavor_mch.15.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		tag = MCH
		from = 1337.1.1
		to = 1821.1.1
		monthly_chance = 10
	}

	trigger = {
		culture = culture:jurchen_culture
		has_variable = chinese_banners
		2000 <= { #at least 2M pops of chinese culture group in our country
			value = this.total_population
			multiply = "culture_group_percentage_in_country(culture_group:chinese_group)"
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
	}

	option = {
		name = flavor_mch.15.a

		add_army_tradition = army_tradition_weak_bonus

		change_gold_effect = { scale = -6 }

		unlock_policy_effect = {
			type = mch_green_standard_army
		}

		add_policy = policy:mch_green_standard_army
	}

	option = {
		name = flavor_mch.15.b

		unlock_policy_effect = {
			type = mch_green_standard_army
		}
	}

	after = {
		remove_variable = chinese_banners
	}
}
```