## [flavor_bra_dynasty.2] 维特尔斯巴赫家族统治的终结

**时间范围**  
事件为一次性触发，无具体时间范围（`from`/`to`），触发后不再重复发生。

**触发条件**  
- 国家拥有修正 `bra_wittelsbacher_neglect`。
- 满足以下任一条件：
  1. 政府类型 **不是** 君主制（`government_type:monarchy`）。
  2. 国家 **不是** 神圣罗马帝国（`international_organization:hre`）的成员。
  3. 同时满足：
     - 政府类型 **是** 君主制。
     - 国家 **是** 神圣罗马帝国的成员。
     - 当前统治者或摄政时的继承人 **没有** 家族，或其家族 **不是** 维特尔斯巴赫家族（`dynasty:wittelsbach_dynasty`）。

**关键效果**  
- **选项：** `flavor_bra_dynasty.2.a`
  - 移除国家修正 `bra_wittelsbacher_neglect`。
  - 如果国家拥有变量 `bra_wittelsbacher_investment_var`，则移除该变量。

**背景介绍**  
该事件标志着维特尔斯巴赫家族在特定地区统治的正式结束。当国家不再由该家族统治，或脱离了神圣罗马帝国框架，甚至改变了政体时，长期存在的“维特尔斯巴赫忽视”修正将被清除，象征着旧统治秩序的影响彻底消散，国家进入新的发展阶段。

**完整事件代码**
```plaintext
flavor_bra_dynasty.2 = {
	type = country_event
	title = flavor_bra_dynasty.2.title
	illustration_tags = {
		10 = happy
		10 = interior
	}

	desc = flavor_bra_dynasty.2.desc
	fire_only_once = yes
	trigger = {
		has_country_modifier = bra_wittelsbacher_neglect
		OR = {
			NOT = { government_type = government_type:monarchy }
			NOT = { is_member_of_international_organization = international_organization:hre }
			AND = {
				government_type = government_type:monarchy
				is_member_of_international_organization = international_organization:hre
				ruler_or_heir_if_regent ?= {
					OR = {
						has_dynasty = no
						NOT = { dynasty = dynasty:wittelsbach_dynasty }
					}
				}
			}
		}
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}
	option = {
		name = flavor_bra_dynasty.2.a
		remove_country_modifier = bra_wittelsbacher_neglect
		if = {
			limit = { has_variable = bra_wittelsbacher_investment_var }
			remove_variable = bra_wittelsbacher_investment_var
		}
	}
}
```