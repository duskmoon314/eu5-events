## flavor_hab.95 维也纳古典主义

**时间范围**：1700.1.1 - 1836.1.1，每月 10% 概率触发

**触发条件**：
- 国家已拥有 `wiener_klassik` 这项进步。

**关键效果**：
- **选项 A** (历史选项)：
  - 为当前主流文化添加 `cultural_tradition_mild_bonus` (文化传统轻度增益)。
  - 为当前主流文化添加 `cultural_influence_mild_bonus` (文化影响力轻度增益)。

**背景介绍**：
维也纳古典主义是18世纪中叶至19世纪初在欧洲音乐史上占据中心地位的艺术风格，以海顿、莫扎特和贝多芬等作曲家为代表。这一事件模拟了奥地利哈布斯堡王朝（HAB）在其首都维也纳成为欧洲音乐文化中心的历史进程。当国家在文化或科技上达到特定里程碑（获得“维也纳古典主义”进步）时，此事件将触发，标志着国家文化软实力的提升，并为其主流文化带来持久的影响力与传统增益。

**完整事件代码**：
```plaintext
flavor_hab.95 = { #Wiener Klassik
	type = country_event
	title = flavor_hab.95.title
	desc = flavor_hab.95.desc

	fire_only_once = yes

	historical_info = flavor_hab.95.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1700.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		has_advance = wiener_klassik
	}

	option = {
		name = flavor_hab.95.a
		historical_option = yes
		culture = {
			add_cultural_tradition = cultural_tradition_mild_bonus
			add_cultural_influence = cultural_influence_mild_bonus
		}
	}
}
```