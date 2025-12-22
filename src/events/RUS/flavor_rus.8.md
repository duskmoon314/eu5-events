## flavor_rus.8 贵族特权：食邑制

### 时间范围
- **事件窗口**：1550.1.1 - 1650.1.1
- **触发概率**：每月 1% 概率

### 触发条件
- 贵族阶层（`estate_type:nobles_estate`）的权力比例大于 25%（`"estate_power(estate_type:nobles_estate)" > 0.25`）。
- 国家尚未授予“食邑制”（`estate_privilege:kormlenije`）这一贵族特权（`NOT = { has_estate_privilege = estate_privilege:kormlenije }`）。
- 国家当前没有摄政王（`has_regent = no`）。

### 关键效果
**选项 A：授予特权**
- **名称**：`flavor_rus.8.a`
- **历史选项**：是（`historical_option = yes`）
- **效果**：授予贵族阶层“食邑制”（`estate_privilege:kormlenije`）特权。

**选项 B：安抚贵族**
- **名称**：`flavor_rus.8.b`
- **效果**：
  - 国家稳定度获得小幅提升（`add_stability = stability_mild_bonus`）。
  - 贵族阶层满意度获得大幅提升（`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }`）。

### 背景介绍
在16至17世纪的俄罗斯，随着中央集权的加强，沙皇与波雅尔（大贵族）阶层之间的关系变得微妙而紧张。贵族们渴望获得更多的地方行政与财政权力，以巩固自身的经济基础和影响力。“食邑制”（Kormlenije）是一种传统的特权，允许贵族从他们治理的地区收取部分税收作为个人收入。此事件反映了沙皇政府面临的选择：是顺应贵族要求，授予其“食邑制”特权以换取支持；还是拒绝特权，转而通过提升稳定度和直接安抚贵族来维持统治。

### 完整事件代码
```pdx
flavor_rus.8 = {
	hide_portraits = yes
	type = country_event
	title = flavor_rus.8.title
	desc = flavor_rus.8.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1550.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	trigger = {
		"estate_power(estate_type:nobles_estate)" > 0.25
		NOT = {	has_estate_privilege = estate_privilege:kormlenije }
		has_regent = no
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		capital = {
			save_scope_as = target_location
		}

		ruler = {
			save_scope_as = target_character
		}
		#event_illustration_estate_background_effect = { background = estate_type:crown_estate }

	}

	option = {
		name = flavor_rus.8.a
		historical_option = yes
		grant_estate_privilege = estate_privilege:kormlenije
	}

	option = {
		name = flavor_rus.8.b
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_bonus
		}
	}

	historical_info = flavor_rus.8.historical_info

}
```