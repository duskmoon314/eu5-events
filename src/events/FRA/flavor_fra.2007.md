## flavor_fra.2007 法国王太子加冕为王

**时间范围：** 1425.1.1 - 1455.1.1（每月 25% 概率）

**触发条件：**
*   国家 `ENG`（英格兰）存在。
*   国家拥有变量 `french_succession_is_contested`。
*   国家拥有统治者。
*   在 `france_region`（法兰西地区）内，至少有 20 个省份的统治者或其最高宗主国 **不是** `ENG`（英格兰）。

**关键效果：**
*   **选项 A：我们应将此胜利归功于圣女贞德**（历史选项）
    *   **触发条件：** 角色 `joan_of_arc`（圣女贞德）存活，且国家拥有修正 `fra_hyw_contested_succession`。
    *   **效果：** 提示“法国王位继承不再有争议”，获得巨量威望与正统性加成，并移除国家修正 `fra_hyw_contested_succession`。
*   **选项 B：英格兰对法国的宣称日益衰弱**
    *   **触发条件：** 角色 `joan_of_arc`（圣女贞德）已故，且国家拥有修正 `fra_hyw_contested_succession`。
    *   **效果：** 提示“法国王位继承不再有争议”，获得大量威望与正统性加成，并移除国家修正 `fra_hyw_contested_succession`。
*   **选项 C：我们应进一步巩固 <统治者名> 的统治**
    *   **触发条件：** 角色 `joan_of_arc`（圣女贞德）已故，且国家拥有修正 `fra_hyw_contested_succession_appeasing_english`。
    *   **效果：** 提示“对英格兰的绥靖政策导致奖励减少”，获得少量威望与正统性加成，并移除国家修正 `fra_hyw_contested_succession_appeasing_english`。
*   **选项 D：我们应将此胜利归功于圣女贞德**（对英格兰绥靖选项）
    *   **触发条件：** 角色 `joan_of_arc`（圣女贞德）存活，且国家拥有修正 `fra_hyw_contested_succession_appeasing_english`。
    *   **效果：** 提示“对英格兰的绥靖政策导致奖励减少”，获得中等威望与正统性加成，并移除国家修正 `fra_hyw_contested_succession_appeasing_english`。
*   **事件后置效果：** 移除国家变量 `french_succession_is_contested`。

**背景介绍：**
此事件模拟了百年战争后期，法国王太子（通常指查理七世）在兰斯加冕为法兰西国王的关键历史时刻。其背景基于查理七世在其父王（查理六世）被剥夺继承权后，凭借以圣女贞德为代表的爱国力量的军事胜利，逐步收复国土并最终确立自身王位合法性的过程。事件的不同选项反映了贞德是否在世以及法国之前对英格兰采取何种政策（强硬对抗或绥靖）对加冕带来的声望与合法性影响。

**完整事件代码：**
```plaintext
flavor_fra.2007 = { # Prince/Dauphin is crowned King of France
    # Based around Charles VII being crowned King of France based around Joan Successes and his father previous disinheritance
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.2007.title
 	desc = flavor_fra.2007.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1425.1.1
		to = 1455.1.1
		monthly_chance = 25
	}

 	trigger = {
		country_exists = c:ENG
		has_variable = french_succession_is_contested
		has_ruler = yes
		region:france_region = {
			any_location_in_region = {
				owner ?= {
					top_overlord_or_this ?= c:ENG
				}
				count < 20
			}
		}
 	}

 	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
        ruler ?= {
            save_scope_as = ruler_fra
        }
		if = {
			limit = {
				character:joan_of_arc ?= { is_alive = yes }
			}
			character:joan_of_arc = {
				save_scope_as = joan_of_arc
			}
		}
 	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

 	option = { # We owe this victory to Jeanne d'Arc
		name = flavor_fra.2007.a
		historical_option = yes
		trigger = {
			character:joan_of_arc ?= { is_alive = yes }
			has_country_modifier = fra_hyw_contested_succession
		}
		custom_tooltip = french_succession_no_longer_contested
		add_prestige = prestige_ultimate_bonus
		add_legitimacy = legitimacy_ultimate_bonus
		if = {
			limit = {
				has_country_modifier = fra_hyw_contested_succession
			}
			remove_country_modifier = fra_hyw_contested_succession
		}
 	}

 	option = { # English claim to France grows ever weaker
		name = flavor_fra.2007.b
		trigger = {
			character:joan_of_arc ?= { is_alive = no }
			has_country_modifier = fra_hyw_contested_succession
		}
		custom_tooltip = french_succession_no_longer_contested
		add_prestige = prestige_extreme_bonus
		add_legitimacy = legitimacy_extreme_bonus
		if = {
			limit = {
				has_country_modifier = fra_hyw_contested_succession
			}
			remove_country_modifier = fra_hyw_contested_succession
		}
 	}

 	option = { # We should cement <ruler_name>'s' rule further
 		name = flavor_fra.2007.c
		trigger = {
			character:joan_of_arc ?= { is_alive = no }
			has_country_modifier = fra_hyw_contested_succession_appeasing_english
		}
		custom_tooltip = english_appeasement_reduced_reward_tt
		add_prestige = prestige_weak_bonus
		add_legitimacy = legitimacy_weak_bonus
		if = {
			limit = {
				has_country_modifier = fra_hyw_contested_succession_appeasing_english
			}
			remove_country_modifier = fra_hyw_contested_succession_appeasing_english
		}
 	}

 	option = { # We owe this victory to Jeanne d'Arc # English Appeasement option
 		name = flavor_fra.2007.d
		trigger = {
			character:joan_of_arc ?= { is_alive = yes }
			has_country_modifier = fra_hyw_contested_succession_appeasing_english
		}
		custom_tooltip = english_appeasement_reduced_reward_tt
		add_prestige = prestige_mild_bonus
		add_legitimacy = legitimacy_mild_bonus
		if = {
			limit = {
				has_country_modifier = fra_hyw_contested_succession_appeasing_english
			}
			remove_country_modifier = fra_hyw_contested_succession_appeasing_english
		}
 	}
	after = {
		remove_variable = french_succession_is_contested
	}
}
```