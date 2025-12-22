## [flavor_cas.1201] 占有权法令

**时间范围**：1480.1.1 - 1600.1.1（每月 1% 概率触发）

**触发条件**：
- 国家拥有变量 `mesta_confirmed`
- 国家拥有统治者

**关键效果**：
- **选项 A (历史选项)**：
  - 解锁并启用政策 `right_of_possesion`（占有权法令）
  - 设置变量 `mesta_expanded`
  - 贵族阶层满意度小幅下降
- **选项 B**：
  - 贵族阶层满意度小幅上升
  - 国库收入增加（规模系数 2）
- **选项 C**：
  - 移除所有省份的 `merino_wool`（美利奴羊毛）修正
  - 设置变量 `abolish_mesta = 1`

**背景介绍**：
该事件涉及西班牙王国（CAS）在15世纪末至17世纪初关于“占有权法令”（Right of Possession）的决策。该法令与“梅斯塔”（Mesta）牧羊主行会密切相关，该行会控制着西班牙的羊毛贸易和牧羊权。事件反映了王室在扩大行会特权以获取稳定收入、安抚贵族阶层或改革乃至废除这一传统制度之间的抉择，其决定对王国的经济结构和阶层关系有深远影响。

**完整事件代码**：
```plaintext
flavor_cas.1201 = { #Right of Posesion
	hide_portraits = yes
	type = country_event
	title = flavor_cas.1201.title
	desc = flavor_cas.1201.desc
	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_wool.dds"
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		from = 1480.1.1
		to = 1600.1.1
		monthly_chance = 1
	}

	immediate = {
		ruler = {
			save_scope_as = target_character
		}
	}

	trigger = {
		has_variable = mesta_confirmed
		has_ruler = yes
	}

	option = {
		name = flavor_cas.1201.a
		historical_option = yes

		unlock_policy_effect = { type = right_of_possesion }
		add_policy = policy:right_of_possesion
		set_variable = mesta_expanded
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}

	option = {
		name = flavor_cas.1201.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		change_gold_effect = { scale = 2 }
	}

	option = {
		name = flavor_cas.1201.c

		custom_tooltip = flavor_cas.1201.c.tt
		hidden_effect = {
			every_owned_location = {
				limit = {
					has_location_modifier = merino_wool
				}
				remove_location_modifier = merino_wool
			}
		}
		set_variable = { name = abolish_mesta value = 1 }
	}
}
```