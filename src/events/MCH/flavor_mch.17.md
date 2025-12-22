## [flavor_mch.17] 女真建国

**时间范围**：1337.1.1 - 1821.1.1（每月 100% 概率）

**触发条件**：
- 国家文化为 `jurchen_culture`（女真文化）。
- 满足以下条件之一：
  - 国际组织 `middle_kingdom`（中央王国）不存在。
  - 国家是国际组织 `middle_kingdom` 的领导者。
- 国家拥有统治者。

**关键效果**：
- **选项 A (flavor_mch.17.a)**：
  - 成立国家 `formable_country:CHI_f`。
  - 隐藏效果：将国家标签更改为 `CHI`，并设置国家标志 `CHI`。
  - 将国家形容词更改为 `QNG_ADJ`。
  - 将国家名称更改为 `QNG`。
  - 将国家地图颜色更改为 `map_QNG`。
- **选项 B (flavor_mch.17.b)**：
  - 增加大量威望 (`prestige_severe_bonus`)。

**背景介绍**：
此事件模拟了女真（Jurchen）部落建立统一政权的历史进程。在满足特定文化和政治条件后，女真统治者面临抉择：是沿用传统部落体制，还是建立一个新的中央集权国家（如历史上的清朝），以谋求更大的政治影响力和领土扩张。

**完整事件代码**：
```pdx
flavor_mch.17 = {
	type = country_event
	title = flavor_mch.17.title
	desc = flavor_mch.17.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MCH
		from = 1337.1.1
		to = 1821.1.1
		monthly_chance = 100
	}

	trigger = {
		culture = culture:jurchen_culture
		OR = {
			NOT = { exists = international_organization:middle_kingdom }
			is_leader_of_international_organization = international_organization:middle_kingdom
		}
		has_ruler = yes
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_mch.17.a

		form_country = formable_country:CHI_f
		hidden_effect = {
			change_country_tag = CHI
			change_country_flag = CHI
		}
		change_country_adjective = QNG_ADJ
		change_country_name = QNG
		change_country_color = map_QNG
	}

	option = {
		name = flavor_mch.17.b

		add_prestige = prestige_severe_bonus
	}
}
```