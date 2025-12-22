## flavor_tur.96 叛国亲王

**时间范围**：1537.1.1 - 1637.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有君主。
- 国家君主拥有超过1名子女。
- 君主至少有一名子女存活且已成年。
- 国家至少有一个正在交战的宿敌，且该宿敌拥有君主。

**关键效果**：
- **选项 A (历史选项)**：
  - 处决叛变的儿子（`scope:traitorous_son`），处决方式为绞杀，执行者为君主。
  - 贵族阶层满意度增加 0.20。
  - 在 200 至 400 天后，静默触发事件 `flavor_tur.97`。
  - 在 600 至 1200 天后，静默触发事件 `flavor_tur.98`。
  - 为当前君主设置变量 `ruler_at_time_of_tur_96`。
- **选项 B**：
  - 国家稳定度遭受严重惩罚。
  - 叛变的儿子（`scope:traitorous_son`）外交能力与军事能力各增加 5 点。
  - 显示自定义提示 `brush_with_death.tt`。

**背景介绍**：
在奥斯曼帝国（TUR）的宫廷政治中，王位继承往往伴随着血腥与阴谋。当帝国与宿敌交战之际，一位成年的王子被发现有通敌叛国的行径，这直接威胁到苏丹的权威与国家的稳定。苏丹面临一个残酷的抉择：是遵循传统，以铁腕处决叛徒以儆效尤，还是网开一面，寄望于其悔过并增强能力以将功补过。这一事件深刻反映了奥斯曼帝国“弑亲法”传统与权力斗争的残酷性。

**完整事件代码**：
```pdx
flavor_tur.96 = { #The Traitor Prince
	type = country_event
	title = flavor_tur.96.title

	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					has_variable = dilsiz
				}
				desc = flavor_tur.96.silent_service.desc
			}
			triggered_desc = {
				trigger = {
					NOT = { has_variable = dilsiz }
				}
				desc = flavor_tur.96.no_silent_service.desc
			}
		}
	}


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1637.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.96.historical_info

	trigger = {

		has_ruler = yes

		root.ruler = {
			num_of_children > 1
			any_child = {
				is_alive = yes
				is_adult = yes
			}
		}

		any_rival = {
   			is_at_war_with = root
   			has_ruler = yes
		}
	}

	immediate =  {

		root.ruler = { save_scope_as = target_ruler }

		root.ruler = {
			random_child = {
				limit = {
					is_alive = yes
					is_adult = yes
				}
				save_scope_as = traitorous_son
			}
		}

		random_rival = {
			limit = {
   				is_at_war_with = root
			}
			save_scope_as = super_sinister_rival
			ruler ?= { save_scope_as = rival_ruler }
		}
	}



	option = {
		name = flavor_tur.96.a
		historical_option = yes

		kill_character = {
			target = scope:traitorous_son
			reason = strangling
			killer = ruler
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = 0.20 }

		trigger_event_silently = {
			id = flavor_tur.97
			days = { 200 400 }
		}

		trigger_event_silently = {
			id = flavor_tur.98
			days = { 600 1200 }
		}

		ruler = {
			set_variable = ruler_at_time_of_tur_96
		}
	}

	option = {
		name = flavor_tur.96.b

		add_stability = stability_severe_penalty

		custom_tooltip = brush_with_death.tt
		scope:traitorous_son = {
			add_dip = 5
			add_mil = 5
		}
	}
}
```