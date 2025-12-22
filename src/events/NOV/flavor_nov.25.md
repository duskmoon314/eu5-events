## [flavor_nov.25] 我们为何信任这个女人？

### 时间范围
- 事件为一次性触发（`fire_only_once = yes`），无具体 `from` 和 `to` 日期限制。
- 无 `monthly_chance` 字段，不适用概率触发。

### 触发条件
- 事件为特定国家事件（`type = country_event`），触发条件未在代码中明确列出（`trigger` 字段缺失），需依赖外部脚本或默认条件。

### 关键效果
**选项：flavor_nov.25.a**
- 效果：增加稳定性轻度惩罚（`add_stability = stability_mild_penalty`）
- AI 选择权重：100%（`factor = 1`）
- 无 `historical_option` 标记，非历史选项。

### 背景介绍
该事件描述了一个国家因信任某位女性而引发的负面后果，导致国内局势出现轻度不稳定。事件插画标签暗示了愤怒的情绪和外部场景，可能与贵族阶层（`nobles_estate`）的互动或影响有关，反映了统治决策中的人际信任风险。

### 完整事件代码
```plaintext
flavor_nov.25 = {
	type = country_event
	fire_only_once = yes
	title = flavor_nov.25.title
	desc = flavor_nov.25.desc
	#Why did we trust this woman?

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_nov.25.a
		add_stability = stability_mild_penalty
		ai_chance = {
			factor = 1
		}
	}
}
```