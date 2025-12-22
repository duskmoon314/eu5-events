## flavor_dan_skane_war.5 购买斯堪尼亚的提议 - 丹麦

**时间范围**  
该事件为一次性事件，无具体 `from` 和 `to` 日期。触发后即失效。

**触发条件**  
- 国家 `SKE`（斯堪尼亚）是 `SWE`（瑞典）的附属国。
- 国家 `SKE` 的政府类型为君主制。

**关键效果**  

**选项 A**  
- 名称：`flavor_dan_skane_war.5.a`
- 效果：向瑞典（`SWE`）静默触发事件 `flavor_dan_skane_war.6`。

**选项 B**  
- 名称：`flavor_dan_skane_war.5.b`
- 效果：
  - 减少少量威望。
  - 减少少量正统性。

**背景介绍**  
该事件模拟了丹麦试图从瑞典手中购买斯堪尼亚地区的历史情境。斯堪尼亚历史上是丹麦的领土，但在17世纪通过《罗斯基勒条约》割让给瑞典。事件中，丹麦可能通过外交或经济手段，尝试重新获得对该地区的控制，反映了北欧国家间长期的地缘政治争夺。

**完整事件代码**  
```plaintext
flavor_dan_skane_war.5 = { #Offer to purchase Scania - Denmark
	type = country_event
	title = flavor_dan_skane_war.5.title
	desc = flavor_dan_skane_war.5.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
		character:johan_offesson = { save_scope_as = target_character }
	}

	trigger = {
		c:SKE = {
			is_subject_of = c:SWE
			government_type = government_type:monarchy
		}
	}

	option = {
		name = flavor_dan_skane_war.5.a
		custom_tooltip = flavor_dan_skane_war.5.a.tt
		c:SWE = {
			trigger_event_silently = flavor_dan_skane_war.6
		}
	}

	option = {
		name = flavor_dan_skane_war.5.b

		add_prestige = prestige_mild_penalty
		add_legitimacy = legitimacy_mild_penalty
	}
}
```