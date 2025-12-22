## flavor_vij.31 帕扎维卡杜发展

**时间范围**：1337.1.1 - 1600.1.1 （每月 2% 概率）
**触发条件**：
- 国家控制 `pazhaverkadu` 地区。
- `pazhaverkadu` 地区 **不是** 乡村定居点（`rural_settlement`）。
- 国库黄金储备 **大于等于** 国家月收入（贸易与税收）的 **3倍**。

**关键效果**：
- **选项 A (`flavor_vij.31.a`)**：
  - 对目标地区（`pazhaverkadu`）施加 **发展度大幅增益**（`development_severe_bonus`）与 **控制度轻度增益**（`control_mild_bonus`）。
  - 国库黄金减少 **2倍月收入**。
- **选项 B (`flavor_vij.31.b`)**：
  - 对目标地区（`pazhaverkadu`）施加 **发展度轻度增益**（`development_mild_bonus`）。

**背景介绍**：
作为维贾亚纳加尔帝国（Vijayanagara）的统治者，您控制着帕扎维卡杜（Pazhaverkadu）地区。该地区虽未被正式开发为乡村定居点，但已展现出巨大的发展潜力。此时国库充盈，您面临一个抉择：是投入巨资进行大规模开发，以快速提升该地区的繁荣与控制力；还是采取更为保守的策略，进行有限度的投资以稳步促进其发展。

**完整事件代码**：
```pdx
flavor_vij.31 = {
	hide_portraits = yes
	type = country_event
	title = flavor_vij.31.title
	desc = flavor_vij.31.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = VIJ
		from = 1337.1.1
		to = 1600.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		owns = location:pazhaverkadu
		location:pazhaverkadu = {
			NOT = { location_rank = location_rank:rural_settlement }
		}
		gold >= {
			value = root.monthly_income_trade_and_tax
			multiply = 3
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		location:pazhaverkadu = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_vij.31.a

		scope:target_location = {
			change_development = development_severe_bonus
			change_control = control_mild_bonus
		}

		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_vij.31.b

		scope:target_location = {
			change_development = development_mild_bonus
		}
	}
}
```