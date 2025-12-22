## flavor_mor.34 萨阿德王朝崛起

### 时间范围
- **发生时间**：1510.1.1 - 1550.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- 国家稳定度 ≤ -10

### 关键效果
**选项 A**：
- 将新创建的人物（穆罕默德·萨阿德）设为新统治者
- 增加少量稳定度

**选项 B**：
- 处决新创建的人物（穆罕默德·萨阿德）
- 大幅降低稳定度

### 背景介绍
该事件模拟了16世纪早期摩洛哥在政局动荡时期，萨阿德家族重要人物穆罕默德·萨阿德的登场。萨阿德王朝后来成为摩洛哥历史上重要的统治王朝，其崛起常与中央权威衰落、地方势力寻求新领导者的历史背景相关联。事件反映了在王国稳定度极低时，一个具有军事和管理才能的强势人物可能被推上权力舞台，或因其威胁现有秩序而被清除的历史抉择。

### 完整事件代码
```plaintext
flavor_mor.34 = {
	type = country_event
	title = flavor_mor.34.title
	desc = flavor_mor.34.desc

	dynamic_historical_event = {
		tag = MOR
		from = 1510.1.1
		to = 1550.1.1
		monthly_chance = 10
	}

	fire_only_once = yes

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	trigger = {
		stability <= -10
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:clergy_estate }

		create_character = {
			estate = estate_type:nobles_estate
			first_name = name_muhammad
			dynasty = dynasty:saadi_dynasty
			birth_date = 1490.5.4
			adm = 65
			dip = 50
			mil = 75
			save_scope_as = target_character
		}

		ruler_or_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_mor.34.a

		set_new_ruler = scope:target_character

		add_stability = stability_mild_bonus
	}

	option = {
		name = flavor_mor.34.b

		kill_character = {
			target = scope:target_character
		}

		add_stability = stability_extreme_penalty
	}
}
```