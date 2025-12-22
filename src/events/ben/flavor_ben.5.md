## [flavor_ben.5] 贵族与民众的不满

### 时间范围
**1450.1.1 - 1821.1.1**（每月 1% 概率触发）

### 触发条件
- 国家为 **BEN**（贝宁）。
- 国家稳定度 **≤ -10**。

### 关键效果
**选项：** `flavor_ben.5.a`
- 所有阶层满意度降低：
  - 贵族阶层：`estate_satisfaction_mild_penalty`
  - 教士阶层：`estate_satisfaction_mild_penalty`
  - 农民阶层：`estate_satisfaction_mild_penalty`
  - 市民阶层：`estate_satisfaction_mild_penalty`

### 背景介绍
在贝宁王国漫长的历史中，当国家陷入严重的动荡与不稳定时，社会各阶层的不满情绪会集中爆发。贵族、教士、农民和市民都可能因中央政府的衰弱而失去信心，这种广泛的社会压力迫使统治者必须谨慎应对，以维持王国的基本秩序。

### 完整事件代码
```pdx
flavor_ben.5 = {
	type = country_event
	title = flavor_ben.5.title
	desc = flavor_ben.5.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BEN
		from = 1450.1.1
		to = 1821.1.1
		monthly_chance = 1
	}
	
	trigger = {
		stability <= -10
	}

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}	
	}

	option = {
		name = flavor_ben.5.a
		
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_penalty
		}
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_penalty
		}
		add_estate_satisfaction = {
			type = estate_type:peasants_estate
			value = estate_satisfaction_mild_penalty
		}
		add_estate_satisfaction = {
			type = estate_type:burghers_estate
			value = estate_satisfaction_mild_penalty
		}
	}
}
```