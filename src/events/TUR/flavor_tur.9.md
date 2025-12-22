## flavor_tur.9 蒂玛尔制度的扩展

### 时间范围
**1437.1.1 - 1537.1.1**，每月有 **5%** 的概率触发。

### 触发条件
- 国家宗教属于穆斯林宗教组。
- 已拥有“蒂玛尔骑兵”科技。
- **未**采用“扩展的蒂玛尔制度”政府改革。

### 关键效果
#### 选项 A：扩展蒂玛尔制度
- **历史选项**
- 社会价值观“中央集权 vs 地方分权”向地方分权方向移动 **5** 点。
- 教士阶层满意度降低 **0.25**。
- 设置变量 `expanded_timariot_system` 为 **1**。
- 如果已采用“基础的蒂玛尔制度”改革，则将其移除。
- 添加“扩展的蒂玛尔制度”政府改革。
- 国家稳定度降低 **10** 点。
- **隐藏效果**：在 **1 至 10 年** 后，为当前国家静默触发事件 `flavor_tur.66`。

#### 选项 B：维持现状
- 社会价值观“中央集权 vs 地方分权”向中央集权方向移动 **5** 点。
- 教士阶层满意度增加 **0.10**。
- 社会价值观“神秘主义 vs 法学”向法学方向移动。

### 背景介绍
该事件模拟了奥斯曼帝国在其扩张和统治时期，对蒂玛尔（Timar）军事采邑制度进行改革的关键决策点。蒂玛尔制度是奥斯曼军事和行政体系的核心，将征服的土地授予西帕希骑兵（Sipahis）作为报酬，以换取其军事服务。随着帝国疆域的扩大和治理复杂性的增加，统治者面临着是否要扩展和深化这一制度的抉择。选择扩展蒂玛尔制度可以巩固地方军事力量，但会加强地方分权并可能削弱中央权威；而选择维持现状则有助于加强中央集权，但可能错失进一步整合新领土和军事资源的机会。

### 完整事件代码
```plaintext
flavor_tur.9 = {
	type = country_event
	title = flavor_tur.9.title
	desc = flavor_tur.9.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.9.historical_info

	trigger = {
		religion.group = religion_group:muslim
		has_advance = timariots
		NOT = {
			has_reform = government_reform:expanded_timariot_system
		}
	}

	option = {
		name = flavor_tur.9.a
		historical_option = yes
		change_societal_value = { type = centralization_vs_decentralization value = -5 }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = -0.25 }
		set_variable = { name = expanded_timariot_system value = 1 }
		if = {
			limit = {
				has_reform = government_reform:basic_timariot_system
			}
			remove_reform = government_reform:basic_timariot_system
		}
		add_reform = government_reform:expanded_timariot_system
		add_stability = -10
		hidden_effect = {
			root = {
				trigger_event_silently = {
					id = flavor_tur.66
					years = { 1 10 }
				}
			}
		}
	}
	option = {
		name = flavor_tur.9.b
		change_societal_value = { type = centralization_vs_decentralization value = 5 }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = 0.10 }
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
	}
}
```