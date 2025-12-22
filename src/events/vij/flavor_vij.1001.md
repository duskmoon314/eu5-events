## flavor_vij.1001 维查耶纳加尔宫廷事件

**时间范围**
*   该事件没有定义 `from` 和 `to` 日期，因此没有固定的发生时间窗口。
*   该事件没有定义 `monthly_chance`，因此触发概率由游戏逻辑或前置事件决定。

**触发条件**
*   该事件代码中没有定义 `trigger` 字段，因此其触发依赖于外部调用（例如，由其他事件 `trigger_event` 触发，或由游戏引擎在特定条件下自动触发）。

**关键效果**
事件提供两个选项：
*   **选项 A (flavor_vij.1001.a)**
    *   对 `ROOT_country`（触发事件的国家）产生以下效果：
        1.  立即非静默触发事件 `flavor_vij.1002`。
        2.  增加少量威望 (`prestige_mild_bonus`)。
        3.  增加少量正统性 (`legitimacy_weak_bonus`)。
*   **选项 B (flavor_vij.1001.b)**
    *   使事件目标国家成为 `c:VIJ`（国家标签为VIJ的国家）的附庸，附庸类型为 `samanta`。
    *   如果目标国家拥有变量 `muslim_southern_indian_country_flag`，则移除该变量。
    *   对 `ROOT_country`（触发事件的国家）产生以下效果：
        1.  如果 `ROOT_country` 拥有变量 `vijayanagar_country_flag`，则移除该变量。
        2.  立即非静默触发事件 `flavor_vij.1003`。

**背景介绍**
此事件描绘了南印度地区，特别是维查耶纳加尔帝国（Vijayanagar）与其周边势力之间复杂的政治互动场景。选项A可能代表了通过内部妥协或展示权威来巩固统治，从而获得威望和正统性。选项B则指向一种更直接的臣服关系，即一个地方势力选择成为维查耶纳加尔的“萨曼塔”（samanta，一种附庸或藩属形式），这通常会引发后续的一系列政治连锁反应。事件插图标签暗示了场景可能发生在室内，并伴随着紧张或愤怒的情绪。

**完整事件代码**
```plaintext
flavor_vij.1001 = {
	type = country_event
	title = flavor_vij.1001.title
	desc = flavor_vij.1001.desc

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:nobles background = pop_type:nobles }
	}

	option = {
		name = flavor_vij.1001.a
		scope:ROOT_country = {
			trigger_event_non_silently = { id = flavor_vij.1002 }
			add_prestige = prestige_mild_bonus
			add_legitimacy = legitimacy_weak_bonus
		}
	}
	option = {
		name = flavor_vij.1001.b
		make_subject_of = { target = c:VIJ type = subject_type:samanta }
		if = {
			limit = {
				has_variable = muslim_southern_indian_country_flag
			}
			remove_variable = muslim_southern_indian_country_flag
		}
		scope:ROOT_country = {
			if = {
				limit = {
					has_variable = vijayanagar_country_flag
				}
				remove_variable = vijayanagar_country_flag
			}
			trigger_event_non_silently = { id = flavor_vij.1003 }
		}
	}
}
```