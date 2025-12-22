## [flavor_pap.28] 儒略历的错误

**时间范围**：1580.1.1 - 1700.1.1（每月 10% 概率）

**触发条件**：
- 国家拥有统治者。
- 统治者的外交能力（`dip`）大于等于 60。

**关键效果**：
- **选项 A** (`flavor_pap.28.a`)：
  - **历史选项**：是
  - 效果：减少 24 金币。
  - 设置变量 `pap_reformed_calendar`。
- **选项 B** (`flavor_pap.28.b`)：
  - 效果：严重损失威望。

**背景介绍**：
该事件反映了16世纪末至17世纪，天主教会（以教皇国为代表）内部关于改革儒略历的讨论。儒略历长期累积的误差导致历法与天文现象脱节，影响了复活节等宗教节日的计算。事件模拟了教皇国统治者面临是否投入资源进行历法改革（即后来格里高利历的引入）的抉择，改革需要付出经济成本，而维持旧历法则可能损害教廷的权威与声望。

**完整事件代码**：
```pdx
flavor_pap.28 = { #Errors of the Julian Calendar
	type = country_event
	title = flavor_pap.28.title
	desc = flavor_pap.28.desc

	fire_only_once = yes

	historical_info = flavor_pap.28.historical_info

	dynamic_historical_event = {
		tag = PAP
		from = 1580.1.1
		to = 1700.1.1
		monthly_chance = 10
	}

	trigger = {
		has_ruler = yes
		ruler = {
			dip >= 60
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_pap.28.a
		historical_option = yes
		change_gold_effect = { scale = -24 }
		custom_tooltip = flavor_pap.28.a.tt
		set_variable = pap_reformed_calendar
	}

	option = {
		name = flavor_pap.28.b
        add_prestige = prestige_severe_penalty
	}
}
```