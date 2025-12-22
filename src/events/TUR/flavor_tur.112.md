## flavor_tur.112 蒂玛尔制度的终结

### 时间范围
**1537.1.1 - 1837.1.1**，每月有 **5%** 的概率触发。

### 触发条件
- 国家必须满足以下条件之一：
  - 拥有政府改革：`basic_timariot_system`（基础蒂玛尔制度）
  - 拥有政府改革：`expanded_timariot_system`（扩展蒂玛尔制度）
- 必须拥有进步：`a_reformation_janissaries_advance`（禁卫军改革进步）

### 关键效果
**选项 A：`flavor_tur.112.a`**
- **历史选项**：是
- 设置变量：`abolished_timariot_system`
- 显示自定义提示：`timars_unavailable.tt`
- 如果拥有改革 `basic_timariot_system`，则移除该改革。
- 如果拥有改革 `expanded_timariot_system`，则移除该改革。
- 移除变量：`expanded_timariot_system`
- 添加政府改革：`sekban_system`（塞克班制度）
- 设置变量：`tur_sekban_system`
- 社会价值观变化：
  - `serfdom_vs_free_subjects`（农奴制 vs 自由民）：向右侧轻微移动
  - `traditionalist_vs_innovative`（传统主义 vs 创新）：向右侧微小移动
- 增加阶层满意度惩罚：`estate_type:nobles_estate`（贵族阶层），轻微惩罚

**选项 B：`flavor_tur.112.b`**
- 增加稳定性惩罚：轻微惩罚
- 社会价值观变化：
  - `serfdom_vs_free_subjects`（农奴制 vs 自由民）：向左侧轻微移动
  - `traditionalist_vs_innovative`（传统主义 vs 创新）：向左侧轻微移动

### 背景介绍
蒂玛尔制度是奥斯曼帝国早期军事与行政体系的核心，通过将土地收入授予西帕希骑兵来维持军队并管理地方。随着帝国扩张、军事技术变革以及中央集权的需求，这一封建式军事采邑制度逐渐变得效率低下且难以控制。尤其是在禁卫军改革之后，帝国面临着维持旧有军事贵族体系与建立现代化、中央化军队之间的抉择。本事件模拟了奥斯曼帝国在1537年至1837年间，可能发生的废除蒂玛尔制度、转向塞克班（Sekban）等新型军事制度的重大改革节点，这一转变深刻影响了帝国的社会结构、军事力量与中央权威。

### 完整事件代码
```txt
flavor_tur.112 = { #The End of the Timars
	type = country_event
	title = flavor_tur.112.title
	desc = flavor_tur.112.desc

	historical_info = flavor_tur.112.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

 		OR = {
			has_reform = government_reform:basic_timariot_system
			has_reform = government_reform:expanded_timariot_system
		}

 		has_advance = a_reformation_janissaries_advance
	}

	option = {
		name = flavor_tur.112.a
		historical_option = yes

		set_variable = abolished_timariot_system
		custom_tooltip = timars_unavailable.tt

		if = {
			limit = {
				has_reform = government_reform:basic_timariot_system
			}
			remove_reform = government_reform:basic_timariot_system
		}

		if = {
			limit = {
				has_reform = government_reform:expanded_timariot_system
			}
			remove_reform = government_reform:expanded_timariot_system
		}

    	remove_variable = expanded_timariot_system

    	add_reform = government_reform:sekban_system

    	set_variable = tur_sekban_system

    	change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }

    	change_societal_value = { type = traditionalist_vs_innovative value = societal_value_tiny_move_to_right }

    	add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}

	option = {
		name = flavor_tur.112.b

		add_stability = stability_mild_penalty

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_left }

		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_minor_move_to_left }
	}
}
```