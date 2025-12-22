## flavor_fra.1003 罗伯特三世的“猫鼬”行动 - 对英格兰的动态通知

**时间范围**
*   事件窗口：未在代码中指定 `from` 和 `to` 日期。
*   触发概率：未在代码中指定 `monthly_chance`。

**触发条件**
此事件为动态通知事件，其触发条件未在本代码片段中定义。通常，此类事件由游戏引擎在满足特定游戏状态或前置事件条件时自动触发。

**关键效果**
事件提供两个选项，其可用性取决于特定人物是否存活：

*   **选项 A (flavor_fra.1002.eng.a)**
    *   **触发条件**：人物 `eng_robert_iii_artois` **已死亡** (`is_alive = no`)。
    *   **效果**：使目标国家 **法兰西 (FRA)** 对我国产生 **愤怒** (`opinion_angry`) 的外交态度修正。

*   **选项 B (flavor_fra.1002.eng.b)**
    *   **触发条件**：人物 `eng_robert_iii_artois` **仍然存活** (`is_alive = yes`)。
    *   **效果**：在我国针对 **法兰西 (FRA)** 的间谍网络中增加 **25** 点间谍网络进度 (`add_spy_network`)。

**背景介绍**
此事件围绕英格兰的阿图瓦伯爵罗伯特三世展开，其绰号“猫鼬”暗示了其可能从事的隐秘或破坏性活动。事件反映了中世纪后期英法两国间复杂的宫廷政治、间谍活动与个人恩怨。当罗伯特三世的状态（存活或死亡）发生变化时，此事件会动态通知玩家，并提供不同的外交或情报操作选择，以应对其对英法关系造成的持续影响。

**完整事件代码**
```pdx
flavor_fra.1003 = { # The Mongoosing of Robert the Third - DYNAMIC Notification for the Eng
	type = country_event
	title = flavor_fra.1002.t
	
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = { character:eng_robert_iii_artois ?= { is_alive = yes } }
				desc = flavor_fra.1002.desc.eng.a
			}
			desc = flavor_fra.1002.desc.eng.b
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_fra.1002.eng.a

		trigger = { character:eng_robert_iii_artois ?= { is_alive = no } }

		add_opinion = {
			target = c:FRA
			modifier = opinion_angry
		}
	}

	option = {
		name = flavor_fra.1002.eng.b

		trigger = { character:eng_robert_iii_artois ?= { is_alive = yes } }

		add_spy_network = {
			target = c:FRA
			value = 25
		}
	}
}
```