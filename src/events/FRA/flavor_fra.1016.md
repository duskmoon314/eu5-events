## [flavor_fra.1016] 诺曼底法令

### 时间范围
1300.1.1 - 1480.1.1（每月 3% 概率）

### 触发条件
- 国家处于和平状态 (`at_war = no`)

### 关键效果
**选项 A**
- 获得大量政府力量 (`add_government_power = government_power_extreme_bonus`)
- 贵族阶层满意度大幅下降 (`add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_radical_penalty }`)

**选项 B**
- 政府力量严重损失 (`add_government_power = government_power_severe_penalty`)
- 市民阶层满意度大幅提升 (`add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_extreme_bonus }`)

### 背景介绍
诺曼底法令是法国王室在14至15世纪期间颁布的一系列旨在规范诺曼底地区行政、法律和税收制度的王室法令。这些法令通常涉及王室与地方贵族、新兴市民阶层之间的权力平衡与利益分配，反映了中世纪晚期法国中央集权与地方特权之间的持续博弈。

### 完整事件代码
```txt
flavor_fra.1016 = { # Ordinance of Normandy
	type = country_event

	title = flavor_fra.1016.t
	desc = flavor_fra.1016.desc

	historical_info = flavor_fra.1016.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = FRA
		from = 1300.1.1
		to = 1480.1.1
		monthly_chance = 3
	}

	trigger = { at_war = no }

	illustration_tags = {
		10 = regular
		10 = interior
	}	
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_fra.1016.a

		add_government_power = government_power_extreme_bonus

		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_radical_penalty
		}
	}

	option = {
		name = flavor_fra.1016.b

		add_government_power = government_power_severe_penalty

		add_estate_satisfaction = { type = estate_type:burghers_estate
			value = estate_satisfaction_extreme_bonus
		}
	}
}
```