## [flavor_dlh.38] 大维齐尔掌权

### 时间范围
**1350.1.1 - 1400.1.1**，每月 **5%** 概率触发。

### 触发条件
- 国家政府类型为 **君主制**。
- 内阁中存在至少一位拥有变量 **`dlh_grand_vizier`** 的人物。
- 王室领地阶层的影响力 **低于 20%**。

### 关键效果
**选项：** `flavor_dlh.38.a`
- 将拥有 `dlh_grand_vizier` 变量的内阁人物设为 **新统治者**。
- 该新统治者及其所有 **后代** 与 **配偶**（只要他们属于本国）的阶层均转变为 **王室领地阶层**。
- 移除该人物身上的 **`dlh_grand_vizier`** 变量。

### 背景介绍
在14世纪后期的德里苏丹国，王室领地阶层的影响力日渐衰微。当一位拥有“大维齐尔”头衔的强势人物出现在宫廷中时，他可能利用这一权力真空，联合其他阶层发动政变，取代现任君主，并将自己和家族的核心成员整合进王室领地体系，以巩固新的统治。

### 完整事件代码
```plaintext
flavor_dlh.38 = {
	type = country_event
	title = flavor_dlh.38.title
	desc = flavor_dlh.38.desc

	illustration_tags = {
		10 = interior
		10 = armed
	}

	dynamic_historical_event = {
		tag = DLH
		from = 1350.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	fire_only_once = yes

	trigger = {
		government_type = government_type:monarchy
		any_cabinet_character ?= {
			has_variable = dlh_grand_vizier
		}

		"estate_power(estate_type:crown_estate)" < 0.2
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:clergy_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
		random_cabinet_character ?= {
			limit = {
				has_variable = dlh_grand_vizier
			}
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_dlh.38.a
		
		set_new_ruler = scope:target_character2

		scope:target_character2 = {
			change_character_estate = estate_type:crown_estate
			every_descendant = {
				limit = {
					owner = root
				}
				change_character_estate = estate_type:crown_estate
			}
			every_spouse = {
				limit = {
					owner = root
				}
				change_character_estate = estate_type:crown_estate
			}
		}

		remove_variable = dlh_grand_vizier
	}
}
```