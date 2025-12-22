## flavor_swe_nov.7 神学辩论

**时间范围**：无明确 `from` 和 `to` 日期限制，事件在满足触发条件后持续有效。

**触发条件**：
- 存在一个名为 `swedish_theologian` 的角色。
- 该 `swedish_theologian` 角色当前存活 (`is_alive = yes`)。

**关键效果**：
- **选项 A：是时候进行一场正式的辩论了！**
  - 设置变量 `can_choose_theologian_for_duel` 为 `yes`。
  - 触发后续事件 `flavor_swe_nov.8`，将在 30 天后发生。
- **选项 B：退缩...**
  - 为国家增加 `prestige_extreme_penalty`（声望极端惩罚）。
  - 移除变量 `can_choose_theologian_for_duel`。

**背景介绍**：
该事件模拟了瑞典与诺夫哥罗德之间可能发生的一场神学辩论。当一位瑞典神学家在场时，诺夫哥罗德可以选择发起一场正式的公开辩论，以捍卫或挑战某种宗教观点。选择退缩则意味着在宗教权威面前示弱，可能导致声望受损。这反映了中世纪至近代早期，宗教辩论在塑造国家声望和意识形态方面的重要作用。

**完整事件代码**：
```pdx
flavor_swe_nov.7 = {
	type = country_event
	title = flavor_swe_nov.7.title
	desc = flavor_swe_nov.7.desc
	
	trigger = {
		exists = scope:swedish_theologian
		scope:swedish_theologian = {
			is_alive = yes
		}
	}

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	
	#Time for a proper debate!
	option = {
		name = flavor_swe_nov.7.a
		custom_tooltip = {
			text = can_choose_theologian_for_duel_tt
			set_variable = { name = can_choose_theologian_for_duel value = yes }
		}
		custom_tooltip = {
			text = flavor_swe_nov.7.a.tt
			scope:sweden_country = {
				trigger_event_silently = {
					id = flavor_swe_nov.8
					days = 30
				}
			}
		}
		ai_chance = {
			factor = 1
		}
	}
	#Back down...
	option = {
		name = flavor_swe_nov.7.b
		add_prestige = prestige_extreme_penalty
		hidden_effect = {
			scope:novgorod_country = {
				remove_variable = can_choose_theologian_for_duel
			}
		}
		ai_chance = {
			factor = 1
		}
	}
}
```