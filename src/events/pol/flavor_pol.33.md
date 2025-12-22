## flavor_pol.33 诉讼程序

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件仅触发一次（`fire_only_once = yes`）。

**触发条件**  
- 事件为一次性触发，无特定 `trigger` 字段条件。

**关键效果**  
- **选项 A：大幅扩展司法权力**  
  - 增加政府权力：`government_power_extreme_penalty`  
  - 增加稳定度：`stability_extreme_penalty`  
  - 变量 `reforms_of_casimir_iii_variable` 增加 0.75  
  - 自定义提示：`greatly_increase_the_positive_gain_from_reforms_tt`

- **选项 B：扩展司法权力**  
  - 增加政府权力：`government_power_severe_penalty`  
  - 增加稳定度：`stability_severe_penalty`  
  - 变量 `reforms_of_casimir_iii_variable` 增加 0.35  
  - 自定义提示：`mild_increase_the_positive_gain_from_reforms_tt`

- **选项 C：略微扩展司法权力**  
  - 增加政府权力：`government_power_mild_penalty`  
  - 增加稳定度：`stability_mild_penalty`  
  - 变量 `reforms_of_casimir_iii_variable` 增加 0.1  
  - 自定义提示：`minor_increase_the_positive_gain_from_reforms_tt`

**背景介绍**  
该事件模拟了波兰王国在卡齐米日三世改革时期面临的司法体系调整。作为中世纪波兰法律体系现代化的一部分，统治者需权衡司法权力的扩展程度，以平衡中央集权与贵族特权，同时推动国家治理改革。事件中的选项反映了不同改革力度对政府权威、社会稳定及长期改革进程的影响。

**完整事件代码**  
```plaintext
flavor_pol.33 = { #Litigation Proceedings
	hide_portraits = yes
	title = flavor_pol.33.title
	desc = flavor_pol.33.desc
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

	option = {	#Greatly expand judicial authority
		name = flavor_pol.33.a

		add_government_power = government_power_extreme_penalty
		add_stability = stability_extreme_penalty
		change_variable = {
			name = reforms_of_casimir_iii_variable
			add = 0.75
		}

		custom_tooltip = greatly_increase_the_positive_gain_from_reforms_tt
	}

	option = {	# expand judicial authority
		name = flavor_pol.33.b
		add_government_power = government_power_severe_penalty
		add_stability = stability_severe_penalty

		change_variable = {
			name = reforms_of_casimir_iii_variable
			add = 0.35
		}

		custom_tooltip = mild_increase_the_positive_gain_from_reforms_tt
	}

	option = { #Minorly expand judicial authority
		name = flavor_pol.33.c
		add_government_power = government_power_mild_penalty
		add_stability = stability_mild_penalty

		change_variable = {
			name = reforms_of_casimir_iii_variable
			add = 0.1
		}

		custom_tooltip = minor_increase_the_positive_gain_from_reforms_tt
	}

	after = {
		trigger_event_silently = {
			id = flavor_pol.34
			days = { 3 5 }
		}
	}
}
```