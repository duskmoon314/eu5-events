## flavor_pol.34 社会制度

**时间范围**  
该事件为一次性事件，无具体时间范围。

**触发条件**  
- 事件仅能触发一次（`fire_only_once = yes`）。
- 事件由游戏内部机制触发，无显式定义的`trigger`条件。

**关键效果**  
**选项 A：**
- 解锁并启用政策“皮奥特库夫-维希利察法令”（`policy:piotrokow_wislica_statutes`）。
- 为国家添加一个持续20年的修正效果（`modifier = piotrokow_wislica_statutes_impact_modifier`）。该修正的效果强度（`size`）为1，并会根据一个名为“卡齐米日三世改革变量”（`var:reforms_of_casimir_iii_variable`）的数值额外增加，增加量为该变量值的50%。
- **（历史选项）** 此选项标记为历史选项（`historical_option = yes`）。

**背景介绍**  
该事件模拟了波兰王国在卡齐米日三世（大帝）统治时期进行的重要法律与社会改革。皮奥特库夫-维希利察法令是这一时期颁布的关键法典，旨在统一和编纂波兰法律，加强王权，规范贵族特权，并对国家的行政、司法和社会结构产生深远影响。此事件代表了将这些历史性改革制度化的关键决策点。

**完整事件代码**
```pdx
flavor_pol.34 = { #Social System
	hide_portraits = yes
	title = flavor_pol.34.title
	desc = flavor_pol.34.desc
	fire_only_once = yes
	illustration_tags = {
		10 = interior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_pol.34.a
		historical_option = yes

		unlock_policy_effect = { type = piotrokow_wislica_statutes }
		add_policy = policy:piotrokow_wislica_statutes
		add_country_modifier = {
			modifier = piotrokow_wislica_statutes_impact_modifier
			years = 20
			mode = add_and_extend
			size = {
				value = 1
				add = {
					desc = "based_on_reform_choices_tt"
					value = var:reforms_of_casimir_iii_variable
					multiply = 0.5
				}
			}
		}
	}

	after = {
		hidden_effect = { remove_variable = reforms_of_casimir_iii_variable }
	}
}
```