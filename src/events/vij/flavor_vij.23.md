## [flavor_vij.23] 卡纳达语文学赞助

**时间范围**：1400.1.1 - 1500.1.1（每月 2% 概率）

**触发条件**：
- 国家中卡纳达语（`language:kannada_language`）的使用人口比例不低于 30%。

**关键效果**：
- **选项 A (flavor_vij.23.a)**：
  - 解锁阶层特权：`kannada_literature_aid`（卡纳达文学援助）。
  - 国库减少一定数额金币（`scale = -1`）。
- **选项 B (flavor_vij.23.b)**：
  - 获得少量威望惩罚（`prestige_mild_penalty`）。

**背景介绍**：
在15世纪，维贾亚纳加尔帝国（Vijayanagara）正处于其文化和政治影响力的顶峰。作为南印度的重要帝国，其境内语言多样，其中卡纳达语是重要的文化和行政语言之一。当卡纳达语在帝国人口中占据显著比例时，宫廷可能面临是否投入资源以促进该语言文学发展的抉择。赞助文学可以巩固文化认同并提升特定阶层的忠诚度，但这也意味着需要从国库中拨出资金。反之，忽视这一文化需求则可能导致统治威望受损。

**完整事件代码**：
```plaintext
flavor_vij.23 = {
	type = country_event
	title = flavor_vij.23.title
	desc = flavor_vij.23.desc

	dynamic_historical_event = {
		tag = VIJ
		from = 1400.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	trigger = {
		language_percentage_in_country = {
			language = language:kannada_language
			value >= 0.3
		}
	}

	immediate = {
		event_illustration_government_estate_effect = yes
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.23.a

		unlock_estate_privilege_effect = { type = kannada_literature_aid }

		change_gold_effect = { scale = -1 }
	}

	option = {
		name = flavor_vij.23.b


		add_prestige = prestige_mild_penalty
	}
}
```