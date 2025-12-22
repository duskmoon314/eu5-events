## flavor_oma.1 阿曼神权统治的巩固

### 时间范围
**1430.1.1 - 1500.1.1**，每月有 **5%** 的概率触发。

### 触发条件
- 国家政体为 `feudal_theocracy`（封建神权制）。
- 统治者属于 `nabhani_dynasty`（纳卜哈尼王朝）。
- 国家稳定度小于或等于 10。

### 关键效果
**选项 A: flavor_oma.1.a**
- **历史选项**：是。
- 增加 `clergy_estate`（教士阶层）的阶层满意度，幅度为 `estate_satisfaction_extreme_bonus`（极端增益）。
- 改变社会价值观：`traditionalist_vs_innovative`（传统主义 vs 创新）向左侧（传统主义方向）移动。
- 设置变量 `oma_theocracy_event_flag`。

**选项 B: flavor_oma.1.b**
- 降低 `clergy_estate`（教士阶层）的阶层满意度，幅度为 `estate_satisfaction_extreme_penalty`（极端惩罚）。
- 改变社会价值观：`centralization_vs_decentralization`（中央集权 vs 地方分权）轻微向左侧（中央集权方向）移动。

### 背景介绍
在15世纪的阿曼，纳卜哈尼王朝的统治与封建神权政体紧密结合。这一时期，统治者的合法性高度依赖于宗教阶层的支持。当国家稳定度不足时，统治者面临一个关键抉择：是进一步强化与教士阶层的神权同盟以巩固统治，还是尝试其他治理方式，这可能引发宗教势力的不满。

### 完整事件代码
```plaintext
flavor_oma.1 = {
	type = country_event
	title = flavor_oma.1.title
	desc = flavor_oma.1.desc
	historical_info = flavor_oma.1.historical_info
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = OMA
		from = 1430.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	trigger = {
		has_reform = government_reform:feudal_theocracy
		ruler ?= { dynasty = dynasty:nabhani_dynasty }
		stability <= 10
	}

	option = {
		name = flavor_oma.1.a

		historical_option = yes

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_bonus }
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_left }
		set_variable = oma_theocracy_event_flag
	}
	option = {
		name = flavor_oma.1.b
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_minor_move_to_left }
	}
}
```