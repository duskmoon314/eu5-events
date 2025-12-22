## flavor_tur.66 恢复岁入

**时间范围**：无明确起止日期（动态事件）
**触发概率**：无明确每月概率（`monthly_chance` 未定义）

### 触发条件
- 国家宗教属于穆斯林宗教组 (`religion.group = religion_group:muslim`)
- 已采用政府改革“扩展的蒂玛尔制度” (`has_reform = government_reform:expanded_timariot_system`)
- 国家拥有统治者 (`has_ruler = yes`)

### 关键效果

**选项 A：恢复岁入**
- **历史选项**：是 (`historical_option = yes`)
- 社会价值“中央集权 vs 地方分权”向中央集权方向移动 2 点 (`change_societal_value = { type = centralization_vs_decentralization value = 2 }`)
- 移除政府改革“扩展的蒂玛尔制度” (`remove_reform = government_reform:expanded_timariot_system`)
- **条件分支**：
  - 若国家稳定度低于 80 (`stability < 80`)，则增加 10 点稳定度 (`add_stability = 10`)
  - 否则，社会价值“神秘主义 vs 法学”向法学方向移动 (`change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }`)
- 教士阶层满意度增加 10% (`add_estate_satisfaction = { type = estate_type:clergy_estate value = 0.10 }`)
- 农民阶层满意度增加 10% (`add_estate_satisfaction = { type = estate_type:peasants_estate value = 0.10 }`)

**选项 B：安抚蒂玛尔领主**
- **触发条件**：统治者外交能力大于 50 (`ruler = { dip > 50 }`)
- 国库收入减少 2 年 (`change_gold_effect = { scale = -2 }`)
- 社会价值“神秘主义 vs 法学”向神秘主义方向移动 (`change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_left }`)

**选项 C：维持现状**
- 教士阶层满意度减少 10% (`add_estate_satisfaction = { type = estate_type:clergy_estate value = -0.10 }`)
- 农民阶层满意度减少 10% (`add_estate_satisfaction = { type = estate_type:peasants_estate value = -0.10 }`)
- 稳定度减少 20 点 (`add_stability = -20`)

### 背景介绍
该事件模拟了奥斯曼帝国（或其他采用穆斯林宗教与蒂玛尔制度的国家）在“扩展的蒂玛尔制度”下可能面临的财政与治理挑战。蒂玛尔制度是一种军事采邑制，将领地的税收权授予军事将领（西帕希），以换取其军事服务。当这一制度过度扩展时，可能导致中央财政收入减少、地方权力坐大。事件的核心抉择在于：是改革制度以恢复中央岁入和控制力，还是通过安抚地方势力来维持现状，抑或是消极应对并承受其带来的不稳定后果。

### 完整事件代码
```pdx
flavor_tur.66 = { #Restore the Revenue
	type = country_event
	title = flavor_tur.66.title
	desc = flavor_tur.66.desc

	historical_info = flavor_tur.66.historical_info

	trigger = {
		religion.group = religion_group:muslim
		has_reform = government_reform:expanded_timariot_system
		has_ruler = yes
	}

	option = {
		name = flavor_tur.66.a
		historical_option = yes

		change_societal_value = { type = centralization_vs_decentralization value = 2 }
		remove_reform = government_reform:expanded_timariot_system

		if = {
			limit = {
				stability < 80
			}
			add_stability = 10
		}
		else = {
			change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate value = 0.10 }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = 0.10 }
	}

	option = {
		name = flavor_tur.66.b
		trigger = {
			ruler = {
				dip > 50
			}
		}

		change_gold_effect = { scale = -2 }
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_left }
	}

	option = {
		name = flavor_tur.66.c

		add_estate_satisfaction = { type = estate_type:clergy_estate value = -0.10 }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = -0.10 }
		add_stability = -20
	}
}
```