## [flavor_swi.1102] 苏黎世辩论

**时间范围**  
事件为一次性触发，无具体 `from` 和 `to` 日期限制，也无 `monthly_chance` 概率。

**触发条件**  
- 事件为一次性事件（`fire_only_once = yes`）。
- 事件通过游戏机制触发，无显式 `trigger` 字段条件。

**关键效果**  
- **选项 A（历史选项）**：
  - 设置变量 `swi_zwingli_won_debate`。
  - 显示自定义提示 `flavor_swi.large_conversion.tt`。
  - 隐藏效果：在拥有的所有地区中，每个天主教人口（`religion:catholic`）的 25% 将分裂并转换为路德宗（`religion:lutheran`）。
- **选项 B**：
  - 设置变量 `swi_zwingli_imprisoned_debate`。
  - 对目标人物（胡尔德莱斯·茨温利）添加持续 1 年的角色修正 `refuses_to_serve_in_cabinet`（拒绝在内阁任职）。

**背景介绍**  
苏黎世辩论是瑞士宗教改革中的关键事件，由改革家胡尔德莱斯·茨温利于 1523 年在苏黎世发起。这场公开辩论挑战了天主教会的权威，推动了新教教义在瑞士的传播，并最终导致苏黎世市议会采纳改革措施，确立了茨温利在瑞士宗教改革中的领导地位。

**完整事件代码**
```plaintext
flavor_swi.1102 = { #Disputation of Zürich
	type = country_event
	title = flavor_swi.1102.title
	desc = flavor_swi.1102.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }

		character:swi_huldrych_zwingli = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_swi.1102.a
		historical_option = yes

		set_variable = swi_zwingli_won_debate
		custom_tooltip = flavor_swi.large_conversion.tt
		hidden_effect = {
			every_owned_location = {
				every_pop = {
					limit = {
						religion = religion:catholic
					}
					split_pop = {
						fraction = 0.25
						religion = religion:lutheran
					}
				}
			}
		}
	}

	option = {
		name = flavor_swi.1102.b

		set_variable = swi_zwingli_imprisoned_debate
		scope:target_character = {
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}
	}
}
```