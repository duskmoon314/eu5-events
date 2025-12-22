## flavor_mam.60 马穆鲁克苏丹国的宗教权威

### 时间范围
**1300.1.1 - 1836.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家拥有统治者 (`has_ruler = yes`)。
- 国家同时控制以下三个地点：
  - 麦加 (`owns = location:mecca`)
  - 麦地那 (`owns = location:medina`)
  - 耶路撒冷 (`owns = location:jerusalem`)

### 关键效果
**选项：`flavor_mam.60.a`**
- 改变社会价值观：将 **神秘主义 vs 法学** 的倾向向 **法学** 方向移动 (`societal_value_move_to_right`)。
- 获得 **大量** 威望 (`prestige_severe_bonus`)。
- 增加 **教士阶层** 的满意度 (`estate_type:clergy_estate`)，获得 **轻微** 的满意度加成 (`estate_satisfaction_mild_bonus`)。

### 背景介绍
作为马穆鲁克苏丹国，同时控制伊斯兰世界三大圣地——麦加、麦地那和耶路撒冷，是确立其作为逊尼派伊斯兰世界守护者和宗教权威领袖地位的基石。这一成就不仅带来了巨大的政治声望，也使其统治者有资格对宗教事务和社会价值观的走向施加决定性的影响，从而巩固国内教士阶层的支持。

### 完整事件代码
```pdx
flavor_mam.60 = {
	type = country_event
	title = flavor_mam.60.title
	desc = flavor_mam.60.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MAM
		from = 1300.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	illustration_tags = { 
		10 = happy
		10 = exterior
	} 

	trigger = {
		has_ruler = yes
		owns = location:mecca
		owns = location:medina
		owns = location:jerusalem
	}

	immediate = {
		ruler = {
			save_scope_as = target_ruler
		}
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_mam.60.a
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
		add_prestige = prestige_severe_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}
}
```