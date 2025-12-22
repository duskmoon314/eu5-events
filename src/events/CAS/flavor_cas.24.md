## flavor_cas.24 阿尔卡拉法令

**时间范围**：1337.1.1 - 1400.1.1（每月 1% 概率触发）

**触发条件**：
- 拥有 `alcala_de_henares` 地区。

**关键效果**：
- **选项 A (历史选项)**：
  - 添加政策：`ordenamiento_de_alcala_policy`。
  - 社会价值观变化：`centralization_vs_decentralization` 向左移动（趋向中央集权）。
- **选项 B**：
  - 增加少量稳定度。
  - 社会价值观变化：`centralization_vs_decentralization` 向右移动（趋向地方分权）。

**背景介绍**：
阿尔卡拉法令是卡斯蒂利亚王国在14世纪颁布的一部重要法典，由阿方索十一世在阿尔卡拉德埃纳雷斯制定。该法令旨在统一王国的法律体系，强化王权，规范司法和行政程序，是卡斯蒂利亚走向中央集权国家过程中的关键法律文献，对后世西班牙的法律制度产生了深远影响。

**完整事件代码**：
```pdx
flavor_cas.24 = { #Ordenamiento de Alcalá
	type = country_event
	title = flavor_cas.24.title
	desc = flavor_cas.24.desc
	image = "gfx/interface/illustrations/institutions/legalism.dds"

	fire_only_once = yes

	historical_info = flavor_cas.24.historical_info

	dynamic_historical_event = {
		tag = CAS
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:alcala_de_henares
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		unlock_policy_effect = {
			type = ordenamiento_de_alcala_policy
		}
	}

	option = {
		name = flavor_cas.24.a
		historical_option = yes

		add_policy = policy:ordenamiento_de_alcala_policy

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
	}

	option = {
		name = flavor_cas.24.b
		add_stability = stability_mild_bonus
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
	}
}
```