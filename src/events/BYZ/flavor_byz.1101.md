## [flavor_byz.1101] 拜占庭贵族影响事件

**时间范围**  
事件无明确 `from` 和 `to` 日期限制，触发概率未指定（无 `monthly_chance` 字段）。

**触发条件**  
事件为拜占庭（BYZ）专属国家事件，无额外触发条件（`trigger` 字段未定义）。

**关键效果**  
- **选项 A**（`flavor_byz.1101.a`）：  
  增加宗教影响力（若有效）——效果值为 `religious_influence_mild_bonus`（轻度加成）。

**背景介绍**  
该事件反映了拜占庭帝国统治阶层（贵族阶层）对国内宗教事务的潜在影响。作为东正教世界的核心，拜占庭的贵族常通过支持教会或参与宗教政策来巩固自身地位，此事件可能模拟贵族在特定时期对宗教权威的推动或干预。

**完整事件代码**  
```txt
flavor_byz.1101 = {
	type = country_event
	title = flavor_byz.1101.title
	desc = flavor_byz.1101.desc
	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = { save_scope_as = target_location }
		c:BYZ = {
			save_scope_as = target_country
			ruler_or_regent ?= { save_scope_as = target_character3 }
		}
	}

	option = {
		name = flavor_byz.1101.a
		add_religious_influence_if_valid = { VALUE = religious_influence_mild_bonus }
	}
}
```