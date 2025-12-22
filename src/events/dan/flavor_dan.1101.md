## [flavor_dan.1101] 佩德·奥克塞被召回任职

**时间范围**  
事件可在游戏时间范围内每月触发，无明确 `from` 和 `to` 日期限制。触发概率未指定（`monthly_chance` 未定义）。

**触发条件**  
- 角色 `dan_peder_oxe` 必须存活（`is_alive = yes`）。

**关键效果**  
- **选项 A（历史选项）**  
  - 名称：`flavor_dan.1101.a`  
  - 效果：  
    - 添加政府权力弱惩罚（`add_government_power = government_power_weak_penalty`）。  
    - 将目标角色（`target_character`，即 `dan_peder_oxe`）移动至当前国家（`move_country = root`）。  
- **选项 B**  
  - 名称：`flavor_dan.1101.b`  
  - 效果：  
    - 添加政府权力弱奖励（`add_government_power = government_power_weak_bonus`）。

**背景介绍**  
该事件涉及丹麦历史人物佩德·奥克塞（Peder Oxe），他是一位重要的政治家和经济改革者。在游戏中，事件模拟了国家可能召回这位有影响力的角色来服务政府的情景，反映了历史上对关键人物的任用决策及其对国家治理的影响。

**完整事件代码**  
```plaintext
flavor_dan.1101 = { #Peder Oxe recalled to service
	type = country_event
	title = flavor_dan.1101.title
	desc = flavor_dan.1101.desc

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:dan_peder_oxe = { save_scope_as = target_character }
	}

	trigger = {
		character:dan_peder_oxe = {
			is_alive = yes
		}
	}

	option = {
		name = flavor_dan.1101.a
		historical_option = yes
		custom_tooltip = flavor_dan.1101.a.tt
		add_government_power = government_power_weak_penalty
		scope:target_character = {
			move_country = root
		}
	}

	option = {
		name = flavor_dan.1101.b
		add_government_power = government_power_weak_bonus
	}
}
```