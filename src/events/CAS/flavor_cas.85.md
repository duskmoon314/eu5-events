## flavor_cas.85 伊比利亚联盟

**时间范围**：1343.1.1 - 1836.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有统治者。
- 国家宗教属于基督教组。
- 伊比利亚地区所有省份满足以下任一条件：
  - 省份不可拥有。
  - 省份的拥有者满足以下任一条件：
    - 拥有者就是触发事件的国家。
    - 拥有者属于基督教组，并且其任何上级或更高级的宗主国是触发事件的国家。

**关键效果**：
- **选项 A** (flavor_cas.85.a) - **历史选项**
  - 获得大量正统性加成。
  - 社会价值观“中央集权 vs 地方分权”大幅向右移动（趋向中央集权）。
- **选项 B** (flavor_cas.85.b)
  - 获得大量威望加成。
  - 社会价值观“中央集权 vs 地方分权”大幅向左移动（趋向地方分权）。

**背景介绍**：
此事件模拟了历史上伊比利亚半岛上可能出现的政治联合或霸权局面，类似于西班牙与葡萄牙的伊比利亚联盟。它反映了当一个基督教国家在伊比利亚地区建立起广泛的控制或影响力时，所面临的选择：是进一步强化中央集权以巩固联盟，还是通过授予地方更多权力来维持稳定并获取声望。

**完整事件代码**：
```txt
flavor_cas.85 = { #The Iberian Union
	type = country_event
	title = flavor_cas.85.title
	desc = flavor_cas.85.desc

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1343.1.1
		to = 1836.1.1
		monthly_chance = 10
	}

	fire_only_once = yes

	historical_info = flavor_cas.85.historical_info

	illustration_tags = {
 		10 = happy
 		10 = interior
	}

	trigger = {
		has_ruler = yes
		religion.group = religion_group:christian
		region:iberia_region = {
			any_location_in_region = {
				count = all
				OR = {
					is_ownable = no
					owner ?= {
						OR = {
							this = root
							AND = {
								religion.group = religion_group:christian
								any_overlord_or_above = { this = root }
							}
						}
					}
				}
			}
		}
	}

	immediate = {
		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_cas.85.a
		historical_option = yes
		add_legitimacy = legitimacy_severe_bonus
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_right
		}
	}

	option = {
		name = flavor_cas.85.b
		add_prestige = prestige_severe_bonus
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_large_move_to_left
		}
	}
}
```