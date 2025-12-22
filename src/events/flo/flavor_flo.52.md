## flavor_flo.52 美第奇长颈鹿之死

**时间范围**  
无明确 `from` 与 `to` 日期，事件为一次性触发，无 `monthly_chance` 概率。

**触发条件**  
事件代码中未包含 `trigger` 字段，表明该事件可能由其他游戏机制（如特定决策、前置事件或脚本）直接调用，而非基于常规条件每月判定。

**关键效果**  
- **选项**：`flavor_flo.52.a`（无 `historical_option` 标记）
- **效果**：移除国家修正 `flo_medici_giraffe_renown`

**背景介绍**  
该事件反映了文艺复兴时期佛罗伦萨美第奇家族饲养的一只著名长颈鹿的死亡。这只长颈鹿是埃及苏丹赠予洛伦佐·德·美第奇的礼物，在15世纪的佛罗伦萨成为奇观和家族威望的象征。它的死亡标志着美第奇家族一个独特文化宣传符号的消逝，可能影响其在意大利诸国中的声誉与软实力。

**完整事件代码**
```txt
flavor_flo.52 = { # Medici Giraffe dies
	type = country_event
	title = flavor_flo.52.title
	desc = flavor_flo.52.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_flo.52.a

		remove_country_modifier = flo_medici_giraffe_renown
	}
}
```