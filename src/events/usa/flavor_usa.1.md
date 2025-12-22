## flavor_usa.1 殖民革命中的议会立场

**时间范围**：无明确起止日期（动态触发事件）

**触发概率**：无明确 `monthly_chance` 设置（由触发条件决定）

### 触发条件
事件仅在满足以下所有条件时触发：
*   国家正处于 `situation:colonial_revolution`（殖民革命）情境中。
*   国家的主流文化属于 `culture_group:british_group`（不列颠文化组）。
*   国家不是任何国家的附庸国。
*   国家首都存在。
*   国家首都位于 `region:east_coast_region`（东海岸地区）。
*   国家已启用议会制度。

### 关键效果
玩家需从以下两个选项中选择其一：

*   **选项 A (flavor_usa.1.a)**
    *   使社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）向“集权”方向发生小幅移动。
    *   使议会议题支持度增加 0.2。

*   **选项 B (flavor_usa.1.b)**
    *   使社会价值观 `centralization_vs_decentralization`（中央集权 vs 地方分权）向“分权”方向发生小幅移动。
    *   使议会议题支持度减少 0.2。

### 背景介绍
此事件模拟了在北美东海岸的英裔殖民地爆发“殖民革命”期间，本土议会内部可能出现的政治分歧。面对殖民地的独立诉求，母国的统治阶层需要在加强中央管控以维护帝国统一，或允许更多地方自治以缓和矛盾之间做出选择，这一决策将影响国家的政治走向和社会价值观。

### 完整事件代码
```plaintext
flavor_usa.1 = {
	type = country_event
	title = flavor_usa.1.title
	desc = flavor_usa.1.desc

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		is_situation_active = situation:colonial_revolution
		culture = {
			has_culture_group = culture_group:british_group
		}
		is_subject = no
		exists = capital
		capital.region = region:east_coast_region

		is_active_parliament = yes
	}

	option = {
		name = flavor_usa.1.a
		
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_right }
		change_parliament_issue_support = 0.2
	}
	option = {
		name = flavor_usa.1.b
		
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
		change_parliament_issue_support = -0.2
	}
}
```