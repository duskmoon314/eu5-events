## [flavor_vij.29] 维贾亚纳加尔帝国的地方神祇

**时间范围**：1337.1.1 - 1800.1.1，每月 2% 概率触发

**触发条件**：
- 国家宗教为印度教（`religion = religion:hindu`）
- 国家是列强（`is_great_power = yes`）

**关键效果**：
- **选项 A (flavor_vij.29.a)**：**历史选项**
  - 解锁阶层特权：`vij_patronization_of_local_gods`（维贾亚纳加尔地方神祇的庇护）
- **选项 B (flavor_vij.29.b)**：
  - 解锁阶层特权：`vij_allowance_of_religious_practices`（允许宗教活动）

**背景介绍**：
作为南印度强大的印度教帝国，维贾亚纳加尔在成为列强后，面临着如何管理其庞大疆域内多样化的地方信仰和宗教实践的问题。统治者需要决定是积极赞助和整合地方神祇崇拜以强化中央权威，还是采取更宽容的政策，允许各种宗教习俗自由发展，以维持社会稳定和不同社群的支持。

**完整事件代码**：
```eu5
flavor_vij.29 = {
	hide_portraits = yes
	type = country_event
	title = flavor_vij.29.title
	desc = flavor_vij.29.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = VIJ
		from = 1337.1.1
		to = 1800.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		religion = religion:hindu
		is_great_power = yes
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:clergy background = pop_type:soldiers }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.29.a

		historical_option = yes

		unlock_estate_privilege_effect = { type = vij_patronization_of_local_gods }
	}

	option = {
		name = flavor_vij.29.b

		unlock_estate_privilege_effect = { type = vij_allowance_of_religious_practices }
	}
}
```