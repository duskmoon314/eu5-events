## flavor_hab.1000 伪造大特权诏书

**时间范围**：1345.1.1 - 1370.1.1 （每月 2% 概率触发）

**触发条件**：
- 国家拥有统治者。
- 国家是神圣罗马帝国（HRE）的成员。
- 国家**不是**神圣罗马帝国的领袖。
- 神圣罗马帝国拥有领袖，且领袖国家拥有统治者。
- 国家拥有维也纳（vienna）地区。
- 统治者的家族是哈布斯堡王朝（habsburg_dynasty）。

**关键效果**：
- **选项 A (历史选项)**：
  - 触发事件 `flavor_hab.1001`，向神圣罗马帝国皇帝提出（无贿赂的）请求。
- **选项 B**：
  - 国家损失 6 倍月收入的金币。
  - 触发事件 `flavor_hab.1002`，向神圣罗马帝国皇帝提出（有贿赂的）请求。
  - 神圣罗马帝国皇帝的国家获得相当于发起国 6 倍月收入的金币。

**背景介绍**：
该事件模拟了哈布斯堡家族在14世纪中期为提升自身地位和特权而采取的关键行动。历史上，哈布斯堡公爵鲁道夫四世于1358-1359年间伪造了《大特权诏书》，旨在宣称奥地利拥有与选帝侯同等的地位和特权，以对抗当时神圣罗马帝国皇帝查理四世颁布的《金玺诏书》对哈布斯堡家族权力的限制。这一事件是哈布斯堡家族巩固和扩张其在帝国内部影响力的早期重要步骤。

**完整事件代码**：
```plaintext
flavor_hab.1000 = { #Forge the Privilegium Maius
	hide_portraits = yes
	type = country_event
	title = flavor_hab.1000.title
	desc = flavor_hab.1000.desc
	#historical_info = flavor_hab.1000.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		tag = STY
		tag = TIR
		from = 1345.1.1
		to = 1370.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		ruler ?= {
			save_scope_as = target_ruler
		}
		international_organization:hre.leader_country = {
			save_scope_as = target_emperor_country
		}
		international_organization:hre.leader_country.ruler = {
			save_scope_as = target_emperor
		}
		root = {
			save_scope_as = origin_country
		}
	}

	trigger = {
		has_ruler = yes
		is_member_of_international_organization = international_organization:hre
		NOT = {
			is_leader_of_international_organization = international_organization:hre
		}
		international_organization:hre = {
			international_organization_has_leader = yes
			leader_country = {
				has_ruler = yes
			}
		}
		owns = location:vienna
		ruler = { dynasty = dynasty:habsburg_dynasty }
	}

	option = {
		name = flavor_hab.1000.a
		historical_option = yes

		scope:target_emperor_country = {
			trigger_event_non_silently = { #Offer the Emperor without bribe
				id = flavor_hab.1001
			}
		}
	}

	option = {
		name = flavor_hab.1000.b

		change_gold_effect = { scale = -6  }
		scope:target_emperor_country = {
			trigger_event_non_silently = { #Offer the Emperor a bribe
				id = flavor_hab.1002
			}
			add_gold = {
				value = scope:origin_country.monthly_income_trade_and_tax
				multiply = 6
			}
		}
	}
}
```