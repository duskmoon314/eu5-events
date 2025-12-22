## [flavor_wls.12] 欧文·格林杜尔起义

**时间范围**：1390.1.1 - 1420.1.1，每月 1% 概率

**触发条件**：
- 角色 `wls_owain_glyndwr` 必须存活。
- 国家是英格兰（ENG）的附庸。
- 国家与英格兰（ENG）接壤。

**关键效果**：
- **选项 A (历史选项)**：
  - 增加贵族阶层满意度（`estate_satisfaction_mild_bonus`）。
  - 对英格兰（ENG）静默触发事件 `flavor_eng.89`。
  - 显示自定义提示 `flavor_wls.12.tt`。
- **选项 B**：
  - 减少 12 金币。

**背景介绍**：
该事件模拟了威尔士贵族欧文·格林杜尔在15世纪初领导的反抗英格兰统治的起义。作为英格兰的附庸，威尔士在格林杜尔的号召下，试图利用与英格兰接壤的地理位置和内部贵族的不满情绪，争取独立或更大的自治权。选项A代表了历史上格林杜尔选择起义并寻求贵族支持的路径，而选项B则可能代表了一种妥协或避免冲突的代价。

**完整事件代码**：
```plaintext
flavor_wls.12 = {
	type = country_event

	fire_only_once = yes

	title = flavor_wls.12.title
	desc = flavor_wls.12.desc

	dynamic_historical_event = {
		tag = WLS
		from = 1390.1.1
		to = 1420.1.1
		monthly_chance = 1
	}

	trigger = {

		character:wls_owain_glyndwr ?= { is_alive = yes }

		is_subject_of = c:ENG

		is_neighbor_of = c:ENG

	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:wls_owain_glyndwr ?= { save_scope_as = owain_glyndwr }

		capital = { save_scope_as = target_location }

	}

	option = {
		historical_option = yes
		name = flavor_wls.12.a

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }

		c:ENG = { trigger_event_silently = flavor_eng.89 }

		custom_tooltip = flavor_wls.12.tt

	}

	option = {
		name = flavor_wls.12.b

		change_gold_effect = { scale = -12 }

	}

}
```