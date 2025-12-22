## flavor_eth.156 贝塔以色列起义

**时间范围**：1450.1.1 - 1500.1.1，每月 2% 概率触发

**触发条件**：
- 国家宗教 **不是** 犹太教 (`religion:judaism`)。
- 国内犹太教人口比例 **大于 2.5%** (`"religion_percentage_in_country(religion:judaism)" > 0.025`)。
- 完全拥有并控制 **塞米恩省** (`own_entire_province = province_definition:semien_province`)。

**关键效果**：
- **选项 A** (`flavor_eth.156.a`)：
  - 使国内所有犹太教人口满意度 **大幅降低** (`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`)。

- **选项 B** (`flavor_eth.156.b`)：
  - 使国内所有犹太教人口满意度 **小幅提升** (`add_pop_satisfaction = pop_satisfaction_mild_bonus`)。
  - 使 **神职人员阶层** 满意度 **大幅降低** (`add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }`)。

**背景介绍**：
在15世纪的埃塞俄比亚帝国，塞米恩省是贝塔以色列（埃塞俄比亚犹太人）社区的重要聚居地。随着帝国中央集权的加强和基督教正统地位的巩固，犹太教社区与统治阶层及国教（埃塞俄比亚正教）之间的矛盾逐渐激化。此事件模拟了在特定历史时期内，因宗教差异和统治压力而可能爆发的犹太社区反抗，迫使统治者必须在安抚少数宗教群体与维持国教及神职人员阶层支持之间做出抉择。

**完整事件代码**：
```pdxscript
flavor_eth.156 = { #Revolt of Beta Israel
	type = country_event
	title = flavor_eth.156.title
	desc = flavor_eth.156.desc

	dynamic_historical_event = {
		tag = ETH
		from = 1450.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	trigger = {
		NOT = { religion = religion:judaism }
		"religion_percentage_in_country(religion:judaism)" > 0.025
		own_entire_province = province_definition:semien_province
	}

	fire_only_once = yes

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_eth.156.a

		custom_tooltip = {
			text = eth_make_all_jewish_pops_unhappy_tt
			every_pop = {
				limit = {
					owner ?= root
					religion = religion:judaism
				}
				add_pop_satisfaction = pop_satisfaction_ultimate_penalty
			}
		}
	}

	option = {
		name = flavor_eth.156.b
		
		custom_tooltip = {
			text = eth_make_all_jewish_pops_happier_tt
			every_pop = {
				limit = {
					owner ?= root
					religion = religion:judaism
				}
				add_pop_satisfaction = pop_satisfaction_mild_bonus
			}
		}

		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_extreme_penalty
		}
	}
}
```