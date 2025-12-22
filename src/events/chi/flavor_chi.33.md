## flavor_chi.33 元朝覆灭与北元建立

**时间范围**：1337.1.1 - 1821.1.1
**触发概率**：每月 10% 概率

### 触发条件
- 国家是元朝中国 (`is_yuan_china = yes`)
- 未处于内战状态 (`in_civil_war = no`)
- 当前国家不是“中华”国际组织的领导者 (`NOT = { international_organization:middle_kingdom.leader_country ?= ROOT }`)

### 关键效果
**选项**：`flavor_chi.33.a`
- 如果当前国家不是 `YUA`，则国家标签将变为 `YUA`
- 国家名称将更改为 `NORTHERN_YUA`

### 背景介绍
此事件模拟了元朝（蒙古帝国在中国建立的王朝）在中原统治的终结。当元朝中央政权衰落，失去对“中华”体系的领导权且国内相对稳定时，该事件可能触发。它标志着元朝政权北撤，退守蒙古草原，并建立“北元”政权，这是蒙古统治从汉地核心区向草原故地收缩的历史转折点。

### 完整事件代码
```plaintext
flavor_chi.33 = {
	type = country_event
	title = flavor_chi.33.title
	desc = flavor_chi.33.desc
	major = yes
	fire_only_once = yes

	dynamic_historical_event = {
		tag = CHI
		tag = YUA
		from = 1337.1.1
		to = 1821.1.1
		monthly_chance = 10
	}
	
	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	trigger = {
		is_yuan_china = yes
		in_civil_war = no
		NOT = { international_organization:middle_kingdom.leader_country ?= ROOT }
	}

	option = {
		name = flavor_chi.33.a

		if = {
			limit = {
				NOT = { tag = YUA }
			}
			change_country_tag = YUA
		}
		change_country_name = NORTHERN_YUA
	}
}
```