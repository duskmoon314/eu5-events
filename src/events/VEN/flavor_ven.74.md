## flavor_ven.74 威尼斯神圣宗教裁判所

**时间范围**：1542.1.1 - 1650.1.1，每月 10% 概率触发

**触发条件**：
- 国家宗教为天主教 (`religion = religion:catholic`)
- 已通过宗教裁判所法律 (`has_law = inquisition_law`)

**关键效果**：
- **选项 A (flavor_ven.74.a)**：
  - 宗教影响力 +10 (`add_religious_influence_if_valid = { VALUE = 10 }`)
  - 稳定度遭受严重惩罚 (`add_stability = stability_severe_penalty`)
  - 获得国家修正“教皇/西班牙宗教裁判所”，持续10年 (`add_country_modifier = { modifier = pap_spanish_inquisition years = 10 mode = add_and_extend }`)
  - 教士阶层满意度获得极大提升 (`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_bonus }`)

- **选项 B (flavor_ven.74.b)**：
  - 宗教影响力 +5 (`add_religious_influence_if_valid = { VALUE = 5 }`)
  - 稳定度遭受轻微惩罚 (`add_stability = stability_mild_penalty`)
  - 获得国家修正“温和宗教裁判所”，持续10年 (`add_country_modifier = { modifier = pap_moderate_inquisition years = 10 mode = add_and_extend }`)
  - 教士阶层满意度获得轻微提升 (`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }`)

- **选项 C (flavor_ven.74.c)**：
  - 宗教影响力 -10 (`add_religious_influence_if_valid = { VALUE = -10 }`)
  - 稳定度获得轻微提升 (`add_stability = stability_mild_bonus`)
  - 教士阶层满意度遭受极大惩罚 (`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }`)

**背景介绍**：
在16至17世纪，作为天主教共和国的威尼斯，面临着如何应对宗教改革冲击、维护国内宗教正统性的挑战。在教皇的推动和西班牙宗教裁判所模式的影响下，威尼斯共和国国内就是否以及如何建立和运行自己的宗教裁判所，以审查异端、巩固天主教信仰，展开了激烈的辩论。不同的选择将深刻影响国家的宗教统一、社会稳定以及与教会阶层的关系。

**完整事件代码**：
```pdx
flavor_ven.74 = { #Venetian Holy Inquisition
	type = country_event
	title = flavor_ven.74.title
	desc = flavor_ven.74.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1542.1.1
		to = 1650.1.1
		monthly_chance = 10
	}

	trigger = {
		religion = religion:catholic
		has_law = inquisition_law
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_ven.74.a
		add_religious_influence_if_valid = { VALUE = 10 }
		add_stability = stability_severe_penalty
		add_country_modifier = { modifier = pap_spanish_inquisition years = 10 mode = add_and_extend }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_bonus }
	}

	option = {
		name = flavor_ven.74.b
		add_religious_influence_if_valid = { VALUE = 5 }
		add_stability = stability_mild_penalty
		add_country_modifier = { modifier = pap_moderate_inquisition years = 10 mode = add_and_extend }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}

	option = {
		name = flavor_ven.74.c
		add_religious_influence_if_valid = { VALUE = -10 }
		add_stability = stability_mild_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }
	}
}
```