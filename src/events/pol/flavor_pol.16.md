## flavor_pol.16 波兰贵族议会（瑟姆）的崛起

**时间范围**：1550.1.1 - 1650.1.1（每月 1% 概率）

**触发条件**：
- 国家为 `POL`（波兰）或 `PLC`（波兰立陶宛联邦）。
- 统治者或摄政王的总能力值低于 250。
- 政府类型为君主制。
- 贵族阶层（`estate_type:nobles_estate`）的影响力大于 50%。
- 满足以下至少一个条件：
  - 未拥有特权 `estate_privilege:golden_liberty`（黄金自由）。
  - 未拥有政府改革 `government_reform:rule_of_the_sejm`（瑟姆统治）。
  - 继承法不是 `heir_selection:elective_succession`（选举继承）。

**关键效果**：
- **选项 A**：
  - 如果未拥有特权“黄金自由”，则授予该特权。
  - 如果继承法不是“选举继承”，则更改为选举继承。
  - 如果未拥有政府改革“瑟姆统治”，则添加该改革。

**背景介绍**：
在16至17世纪的波兰立陶宛联邦，随着王权的相对衰弱和贵族（什拉赫塔）力量的增强，贵族议会（瑟姆）逐渐成为国家政治生活的核心。这一时期，贵族阶层通过“黄金自由”等一系列特权，极大地限制了君主的权力，确立了独特的贵族民主制（“贵族共和国”）。本事件模拟了在特定条件下，贵族阶层利用君主能力不足的时机，推动政治体制向更有利于自身的方向转变，最终确立了瑟姆在国家治理中的主导地位以及国王的选举制。

**完整事件代码**：
```plaintext
flavor_pol.16 = {
	type = country_event
	title = flavor_pol.16.title
	desc = flavor_pol.16.desc
	historical_info = flavor_pol.16.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1550.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	trigger = {
		ruler_or_regent ?= { total_abilities < 250 }
		government_type = government_type:monarchy
		"estate_power(estate_type:nobles_estate)" > 0.5
		OR = {
			NOT = { has_estate_privilege = estate_privilege:golden_liberty }
			NOT = { has_reform = government_reform:rule_of_the_sejm }
			NOT = { succession_law = heir_selection:elective_succession }
		}
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_variable = had_sejm_event_variable
	}

	option = {
		name = flavor_pol.16.a

		if = {
			limit = {
				NOT = { has_estate_privilege = estate_privilege:golden_liberty }
			}
			grant_estate_privilege = estate_privilege:golden_liberty
		}
		if = {
			limit = {
				NOT = { succession_law = heir_selection:elective_succession }
			}
			change_heir_selection = heir_selection:elective_succession
		}
		if = {
			limit = {
				NOT = { has_reform = government_reform:rule_of_the_sejm }
			}
			add_reform = government_reform:rule_of_the_sejm
		}
	}
}
```