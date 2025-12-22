## [flavor_mor.22] 维齐尔经济改革

**时间范围**  
无明确起止日期（动态事件），满足条件后每月触发概率未指定（`monthly_chance` 未定义）

**触发条件**  
- 国家已采用政府改革：`powerful_vizierships_reform`（强大的维齐尔制度）
- 国家未拥有修正：`viziernomics_modifier`（维齐尔经济学修正）

**关键效果**  
- **选项 A**（`flavor_mor.22.a`）：  
  为国家添加修正 `viziernomics_modifier`，持续 5 年（若已存在则延长持续时间）

- **选项 B**（`flavor_mor.22.b`）：  
  - 增加少量政府力量（`government_power_mild_bonus`）  
  - 大幅降低稳定度（`stability_extreme_penalty`）  
  - 降低变量 `viziership_variable` 值 0.05（对应提示文本 `easier_to_repeal_viziership_tt`，暗示维齐尔制度更易废除）

- **选项 C**（`flavor_mor.22.c`）：  
  - 减少国家金钱（效果规模 -2）  
  - 随机一个贵族阶层（`estate_type:nobles_estate`）获得金钱，数额为国家月总收入的两倍

**背景介绍**  
在采用强大维齐尔制度的国家中，维齐尔（高级官员）的经济管理能力成为国家治理的关键。此事件反映了维齐尔试图推行经济改革时可能面临的抉择：是授予维齐尔更大的经济控制权以提升效率，还是通过削弱其影响力来维护传统贵族利益，抑或在两者间寻求妥协。

**完整事件代码**  
```pdx
flavor_mor.22 = {
	type = country_event
	title = flavor_mor.22.title
	desc = flavor_mor.22.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"

	trigger = {
		has_reform = government_reform:powerful_vizierships_reform
		NOT = { has_country_modifier = viziernomics_modifier }
	}

	immediate = {
		ruler_or_regent ?= { save_scope_as = target_character }
	}

	option = {
		name = flavor_mor.22.a

		add_country_modifier = {
			modifier = viziernomics_modifier
			years = 5
			mode = add_and_extend

		}
	}

	option = {
		name = flavor_mor.22.b

		add_government_power = government_power_mild_bonus
		add_stability = stability_extreme_penalty
		custom_tooltip = {
			text = easier_to_repeal_viziership_tt
			change_variable = {
				name = viziership_variable
				subtract = 0.05
			}
		}
	}

	option = {
		name = flavor_mor.22.c

		change_gold_effect = { scale = -2 }
		random_estate = {
			limit = {
				estate_type = estate_type:nobles_estate
			}
			estate_add_gold = {
				value = {
					add = root.monthly_income_total
					multiply = 2
				}
			}
		}
	}
}
```