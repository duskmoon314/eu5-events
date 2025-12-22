## [flavor_usa.7] 原住民政策选择

**时间范围**：无明确起止日期（`fire_only_once = yes`，仅触发一次）

**触发概率**：无明确每月概率（`fire_only_once` 事件，满足条件后触发一次）

**触发条件**：
- 当前国家处于 `situation:colonial_revolution`（殖民革命）状态中。
- 国家主流文化属于 `culture_group:british_group`（不列颠文化组）。
- 国家不是附庸国（`is_subject = no`）。
- 国家首都存在（`exists = capital`）。
- 首都位于 `region:east_coast_region`（东海岸地区）。
- 国家**未**采用 `native_integration`（原住民融合）政策。
- 国家已研究 `native_policy_advance`（原住民政策）科技。

**关键效果**：
- **选项 A (flavor_usa.7.a)**
  - **历史选项**：是
  - 效果：为国家添加 `policy:native_integration`（原住民融合）政策。

- **选项 B (flavor_usa.7.b)**
  - **历史选项**：否
  - 效果：为国家增加 `prestige_mild_bonus`（少量威望）。

**背景介绍**：
在北美殖民革命时期，由不列颠文化背景的殖民者建立的新兴国家，其首都位于东海岸地区。面对如何处理与原住民部落关系的问题，国家决策层产生了分歧。一方主张采取融合政策，将原住民纳入国家体系；另一方则倾向于维持现状，通过其他方式巩固国家声望。

**完整事件代码**：
```plaintext
flavor_usa.7 = {
	type = country_event
	title = flavor_usa.7.title
	desc = flavor_usa.7.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }

	}

	trigger = {
		is_situation_active = situation:colonial_revolution
		culture = {
			has_culture_group = culture_group:british_group
		}
		is_subject = no
		exists = capital
		capital.region = region:east_coast_region

		NOT = {
			has_policy = native_integration
		}
		has_advance = native_policy_advance
	}

	option = {
		name = flavor_usa.7.a
		historical_option = yes
		
		add_policy = policy:native_integration
	}
	option = {
		name = flavor_usa.7.b

		add_prestige = prestige_mild_bonus
	}
}
```