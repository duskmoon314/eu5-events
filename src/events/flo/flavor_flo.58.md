## [flavor_flo.58] 美第奇银行创立事件

**时间范围**  
事件为起始事件，无特定时间范围（`from` 和 `to` 未在代码中定义），触发后立即执行。

**触发条件**  
事件为起始事件，无特定触发条件（`trigger` 字段未在代码中定义），由游戏逻辑直接触发。

**关键效果**  
- **选项**：`flavor_flo.58.a`（无 `historical_option` 标记）
  - 获得金币：数量等于本地变量 `amount_of_gold_for_medici` 的值。
  - 自定义提示：`FLO_events_will_fire_to_give_more_banks`（后续将触发更多银行相关事件）。

**事件后续**  
- 设置变量 `flo_bank_counter` 的值为 `1`。
- 清除已保存的作用域 `medici_bank_founder`。
- 在 `2` 至 `4` 年后，静默触发事件 `flavor_flo.59`。

**背景介绍**  
该事件模拟了历史上著名的美第奇银行（Medici Bank）的创立。美第奇银行是文艺复兴时期欧洲最具影响力的金融机构之一，由美第奇家族在佛罗伦萨建立，其金融网络遍布欧洲，不仅积累了巨额财富，也为美第奇家族的政治、文化和艺术影响力奠定了基础。此事件标志着玩家国家（或特定实体）获得了类似美第奇银行的初始金融资源，并预示着后续银行相关事件的发展。

**完整事件代码**
```plaintext
flavor_flo.58 = { # Starting Event for Medici Bank https://en.wikipedia.org/wiki/Medici_Bank
	type = country_event
	title = flavor_flo.58.title
	desc = flavor_flo.58.desc
	historical_info = flavor_flo.58.historical_info

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_flo.58.a

		add_gold = local_var:amount_of_gold_for_medici

		custom_tooltip = FLO_events_will_fire_to_give_more_banks
	}

	after = {
		set_variable = {
			name = flo_bank_counter
			value = 1
		}
		clear_saved_scope = medici_bank_founder
		trigger_event_silently = {
			id = flavor_flo.59
			years = { 2 4 }
		}
	}
}
```