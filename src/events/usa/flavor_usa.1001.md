## flavor_usa.1001 法律改革

### 时间范围
- **生效期**：无明确 `from` 和 `to` 日期限制
- **触发概率**：无 `monthly_chance` 字段，为条件触发事件

### 触发条件
- 事件类型为国家事件，由游戏引擎在满足特定条件时触发（具体触发逻辑未在代码中直接定义，通常由其他事件或条件链调用）。

### 关键效果
- **选项 A**：`flavor_usa.1001.a`
  - **历史选项**：是
  - 对 `target_io`（即由事件触发国领导的、类型为 `colonial_federation` 的任意国际组织）的所有成员国生效：
    - 添加国家修正 `reform_of_law`，持续 5 年（模式为叠加并延长）。
    - 社会价值观 `centralization_vs_decentralization` 向“右”（即集权方向）发生巨大变动。
- **选项 B**：`flavor_usa.1001.b`
  - 对 `target_io` 的所有成员国生效：
    - 社会价值观 `centralization_vs_decentralization` 向“左”（即分权方向）发生巨大变动。

### 背景介绍
此事件模拟了在一个由该国领导的殖民联邦类国际组织中，推行法律改革所引发的政治抉择。改革的方向将深刻影响各成员国的治理结构，是在联邦层面加强中央集权以推行统一法律，还是尊重各成员国的自治传统、维持或加强地方分权，成为摆在领导者面前的重大议题。选择将直接塑造该国际组织未来的政治整合程度与发展路径。

### 完整事件代码
```pdx
flavor_usa.1001 = {
	type = country_event
	title = flavor_usa.1001.title
	desc = flavor_usa.1001.desc

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		trigger_event_silently = {
			id = flavor_usa.1002
			days = 20
		}

		random_international_organizations_member_of = {
			limit = {
				international_organization_type = international_organization_type:colonial_federation
				leader_country = root
			}
			save_scope_as = target_io
		}
	}

	option = {
		name = flavor_usa.1001.a
		historical_option = yes

		scope:target_io = {
			every_international_organization_member = {
				add_country_modifier = {
					modifier = reform_of_law
					years = 5
					mode = add_and_extend
				}
				change_societal_value = { type = centralization_vs_decentralization value = societal_value_huge_move_to_right }
			}
		}
	}
	option = {
		name = flavor_usa.1001.b

		scope:target_io = {
			every_international_organization_member = {
				change_societal_value = { type = centralization_vs_decentralization value = societal_value_huge_move_to_left }
			}
		}
	}
}
```