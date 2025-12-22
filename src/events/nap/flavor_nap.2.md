## [flavor_nap.2] 那不勒斯王位退位事件

**时间范围**  
事件未指定具体 `from` 和 `to` 日期，也未设置 `monthly_chance` 概率，为条件触发型事件。

**触发条件**  
事件代码中未明确列出 `trigger` 字段，通常由游戏内部机制（如特定君主退位、继承事件链）触发。

**关键效果**  
- **选项 A**：`flavor_nap.2.a`  
  效果：增加少量威望（`add_prestige = prestige_mild_bonus`）

**背景介绍**  
该事件模拟了那不勒斯王国（NAP）君主退位的历史情境。在游戏中，当特定统治者退位时，此事件可能被触发，反映了王位更迭对国家威望的影响。事件通过增加威望来体现新统治者或政权平稳过渡所带来的稳定性和合法性提升。

**完整事件代码**  
```plaintext
flavor_nap.2 = { #The Abdication of [GetCountry('NAP').GetGovernment.GetPreviousRuler.GetName]
	type = country_event
	title = flavor_nap.2.title
	desc = flavor_nap.2.desc

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_nap.2.a
		add_prestige = prestige_mild_bonus
	}
}
```