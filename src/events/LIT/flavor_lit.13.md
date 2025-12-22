## [flavor_lit.13] 立陶宛王室联姻提议

### 时间范围
- 事件为一次性触发事件（`fire_only_once = yes`），无具体 `from` 和 `to` 日期限制。
- 无 `monthly_chance` 设置。

### 触发条件
此事件为脚本触发事件，无显式 `trigger` 条件。通常由其他事件（如 `flavor_lit.14`）或游戏机制触发。

### 关键效果
- **选项 A (flavor_lit.13.a)**：
  - **历史选项**：无 `historical_option = yes` 标记。
  - 设置一个名为 `accepted_mos_marriage_offer_variable` 的变量，持续时间为2年。
  - 核心效果：
    - 使当前统治者或摄政（`target_character`）与一名符合条件的成年子女（`target_character3`）结婚。
    - 为立陶宛（`c:LIT`）与联姻对象国家之间添加“王朝联系”的相互意见修正。
    - 显示自定义提示：此次联姻可能导向和平的联合。
    - 为立陶宛触发后续事件 `flavor_lit.14`。

- **选项 B (flavor_lit.13.b)**：
  - 无具体效果描述。

### 背景介绍
此事件模拟了中世纪晚期至近代早期立陶宛大公国常见的政治联姻场景。为了巩固统治、稳定国内贵族（特别是贵族阶层）的支持，或为未来的王朝联合铺平道路，大公或摄政可能会安排王室成员与国内其他有影响力的贵族家族联姻。选项A代表了接受这一政治联姻，旨在加强内部团结并可能为未来的和平统一创造条件。

### 完整事件代码
```pdx
flavor_lit.13 = {
	hide_portraits = yes
	type = country_event

	title = flavor_lit.11.title
	desc = flavor_lit.13.desc

	fire_only_once = yes

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:LIT = {
			ruler_or_regent = { save_scope_as = target_character }
		}
		ruler_or_regent = {
			save_scope_as = target_character2
			random_child = {
				limit = {
					is_alive = yes
					is_adult = yes
					has_available_marriage_slot = yes
					NOT = { is_same_gender = c:LIT.ruler }
					NOT = { is_close_relative = c:LIT.ruler }
					modifier:blocked_from_marriage = no
				}
				save_scope_as = target_character3
			}
		}
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_lit.13.a

		hidden_effect = {
			set_variable = {
				name = accepted_mos_marriage_offer_variable
				years = 2
			}
		}

		show_as_tooltip = {
			scope:target_character = {
				marry_character = scope:target_character3
			}
			add_opinion_mutual_effect = {
				modifier = opinion_dynastic_ties
				target = c:LIT
			}
			custom_tooltip = may_lead_to_peaceful_union
		}

		c:LIT = {
			trigger_event_non_silently = flavor_lit.14
		}
	}

	option = {
		name = flavor_lit.13.b

	}
}
```