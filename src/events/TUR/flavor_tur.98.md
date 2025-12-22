## flavor_tur.98 法兰西的戏剧（由 flavor_tur.96 触发）

**时间范围**：无特定时间范围（`from` 和 `to` 未在代码中定义），事件触发概率未指定（`monthly_chance` 未在代码中定义）。

**触发条件**：
*   国家必须拥有一位君主。
*   当前君主必须拥有变量 `ruler_at_time_of_tur_96`。
*   国家 `FRA`（法兰西）必须存在。

**关键效果**：
*   **选项 A (flavor_tur.98.a)**
    *   **历史选项**：是
    *   获得少量政府力量加成 (`government_power_mild_bonus`)。
*   **选项 B (flavor_tur.98.b)**
    *   根据法兰西对本国（奥斯曼）的态度产生不同效果：
        *   如果法兰西对本国态度 ≤ 50：法兰西将拒绝请求，并获得对本国“无理要求”的负面意见修正 (`outrageous_demands`)，同时本国获得少量威望加成 (`prestige_weak_bonus`)。
        *   如果法兰西对本国态度 > 50：法兰西将同意请求，并获得对本国“奥斯曼宫廷的求爱”的正面意见修正 (`tur_courting_the_sublime_porte`)，同时本国获得中等威望加成 (`prestige_mild_bonus`)。
*   **选项 C (flavor_tur.98.c)**
    *   **触发条件**：国家稳定度低于 90。
    *   获得少量稳定度加成 (`stability_weak_bonus`)。
    *   降低贵族阶层满意度 0.20 (`add_estate_satisfaction = { type = estate_type:nobles_estate value = -0.20 }`)。

**背景介绍**：
此事件是奥斯曼帝国历史事件链条中的一环，由前序事件 `flavor_tur.96` 触发。它模拟了奥斯曼宫廷在处理与法兰西王国关系时可能面临的外交抉择。事件标题“法兰西的戏剧”暗示了这可能涉及一场外交博弈或文化事件，需要君主在巩固国内统治、争取外部支持或安抚内部贵族等不同策略间做出选择。

**完整事件代码**：
```plaintext
flavor_tur.98 = { #The French Play, triggered by flavor_tur.96
	type = country_event
	title = flavor_tur.98.title
	desc = flavor_tur.98.desc

	historical_info = flavor_tur.98.historical_info

	trigger = {

		has_ruler = yes

		ruler ?= {
			has_variable = ruler_at_time_of_tur_96
		}

		country_exists = c:FRA

	}

	immediate =  {

		root.ruler = { save_scope_as = target_ruler }

	}

	option = {
		name = flavor_tur.98.a
		historical_option = yes

		add_government_power = government_power_mild_bonus
	}

	option = {
		name = flavor_tur.98.b


		if = {
			limit = {
				c:FRA = {
					opinion = { target = c:TUR value <= 50 }
				}
			}
			custom_tooltip = france_will_refuse.tt
			c:FRA = {
				add_opinion = {
					target = root
					modifier = outrageous_demands
				}
			}
			add_prestige = prestige_weak_bonus
		}
		else = {
			custom_tooltip = france_will_aquiesce.tt
			c:FRA = {
				add_opinion = {
					target = root
					modifier = tur_courting_the_sublime_porte
				}
			}
			add_prestige = prestige_mild_bonus
		}
	}

	option = {
		name = flavor_tur.98.c

		trigger = {
			stability < 90
		}

		add_stability = stability_weak_bonus

		add_estate_satisfaction = { type = estate_type:nobles_estate value = -0.20 }
	}

	after = {

		remove_variable = ruler_at_time_of_tur_96
	}
}
```