## flavor_fra.2103 那不勒斯后续

**时间范围**：1470.1.1 - 1510.1.1，每月 100% 概率触发

**触发条件**：
*   法国处于和平状态。
*   法国拥有变量 `france_italian_interests`。
*   那不勒斯与法国处于联合统治状态。
*   法国拥有君主。
*   米兰拥有君主且处于和平状态。

**关键效果**：
*   **选项 A：我们将捍卫统治那不勒斯的权利！**
    *   **历史选项**：是
    *   所有独立的意大利国家（非法国附庸、非法国盟友、非米兰）对法国产生负面看法。
    *   若法国与米兰结盟且米兰由AI控制，则解除法-米同盟，并互相产生负面看法。
    *   AI选择权重：70%
*   **选项 B：洗劫那不勒斯国库并放弃那不勒斯**
    *   法国获得相当于那不勒斯12个月收入的金币。
    *   法国损失少量正统性。
    *   那不勒斯首都发展度下降，繁荣度大幅下降。
    *   所有独立的意大利国家（非法国附庸、非法国盟友、非米兰）对法国产生负面看法。
    *   若法国与米兰结盟且米兰由AI控制，则解除法-米同盟，并互相产生负面看法。
    *   若法国领导“法国外国联盟”且米兰为其成员（且对法国看法<125），则将米兰逐出该联盟。
    *   AI选择权重：25%
*   **选项 C：放弃我们对那不勒斯的主张，允许那不勒斯选举新君主**
    *   在那不勒斯首都降低15点敌对度。
    *   那不勒斯产生一位新君主（行政50，外交45，军事55，年龄30），并使其成为统治者。
    *   若那不勒斯是附庸，则其宗主国会取消附庸关系。
    *   若法国领导“法国外国联盟”，则解散该联盟。
    *   所有独立的意大利国家（非法国附庸、非法国盟友、非米兰）对法国产生负面看法（但程度较轻）。
    *   若法国与米兰结盟且米兰由AI控制，则解除法-米同盟，并互相产生负面看法。
    *   AI选择权重：5%

**背景介绍**：
在15世纪末至16世纪初，法国国王查理八世及其继任者路易十二对意大利半岛发动了多次战争，试图确立对那不勒斯等地的统治权。这一系列军事行动被称为“意大利战争”的开端。本事件模拟了法国在初步控制那不勒斯后所面临的政治抉择：是巩固统治、掠夺财富后撤离，还是放弃主张以缓和与意大利诸国的紧张关系。每个选择都将深刻影响法国在意大利半岛的声誉和地缘政治格局。

**完整事件代码**：
```pdx
flavor_fra.2103 = { # The Neapolitan Aftermath
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.2103.t
 	desc = flavor_fra.2103.desc
	historical_info = flavor_fra.2103.historical_info

	dynamic_historical_event = {
		tag = FRA
		from = 1470.1.1
		to = 1510.1.1
		monthly_chance = 100
	}

 	trigger = {
		at_war = no
		has_variable = france_italian_interests
		c:NAP ?= {
			in_union_with = c:FRA
		}
		has_ruler = yes
		c:MLO ?= {
			has_ruler = yes
			at_war = no
		}
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}	

 	immediate = {	
		event_illustration_estate_background_effect = { background = estate_type:nobles_estate }
		set_variable = { name = naples_under_france value = 1 }
		c:NAP = {
			save_scope_as = naples_treasury
		}
        c:MLO = {
            ruler ?= {
                save_scope_as = ruler_mlo
            }
        }
        ruler ?= {
            save_scope_as = ruler_fra
        }
		remove_variable = enabled_formalized_relations
 	}

 	option = { # We will defend our right to rule Naples!
		name = flavor_fra.2103.a
		historical_option = yes
		custom_tooltip = every_independent_italian_state_loses_opinion
		custom_tooltip = formalize_disabled_tt
		hidden_effect = {
			every_known_country = {
				limit = {
					any_international_organizations_member_of = {
						OR = {
							this = international_organization:foreign_league_france
							this = international_organization:foreign_league_hre
							this = international_organization:foreign_league_iberia
							this = international_organization:italian_league_3
							this = international_organization:italian_league_2
							this = international_organization:italian_league_1
						}
						NOT = { has_member = root }
					}
					capital.region = region:italy_region
					NOT = { is_subject_of = c:FRA }
					NOT = { is_allied_with = { target = c:FRA } }
					NOT = { tag = MLO }
				}
				add_opinion = { target = c:FRA modifier = opinion_fra_aggressive_entrance_into_italy }
			}
		}
		hidden_effect = {
			every_known_country = {
				limit = {
					capital.region = region:italy_region
					NOT = { is_subject_of = c:FRA }
					is_allied_with = { target = c:FRA }
					NOT = { tag = MLO }
				}
				add_opinion = { target = c:FRA modifier = opinion_fra_allied_aggression_concerns }
			}
		}
		if = {
			limit = {
				is_allied_with = { target = c:MLO }
				c:MLO = {
					is_ai = yes
				}
			}
			remove_relation = {
				first = c:FRA
				second = c:MLO
				type = relation_type:alliance
			}
			reverse_add_opinion = { target = c:MLO modifier = opinion_fra_aggressive_entrance_into_italy }
			add_opinion = { target = c:MLO modifier = opinion_mlo_betrayal }
		}
		ai_chance = {
			factor = 0.7
		}
 	}

 	option = { # Plunder the Napoli treasury and abandon Naples
		name = flavor_fra.2103.b
		custom_tooltip = every_independent_italian_state_loses_opinion
		custom_tooltip = formalize_disabled_tt
		add_legitimacy = legitimacy_mild_penalty
		add_gold = {
			value = scope:naples_treasury.monthly_income_trade_and_tax
			multiply = 12
		}
		c:NAP.capital = {
			change_development = development_mild_penalty
			change_prosperity = prosperity_radical_penalty
		}
		hidden_effect = {
			every_known_country = {
				limit = {
					capital.region = region:italy_region
					NOT = { is_subject_of = c:FRA }
					NOT = { is_allied_with = { target = c:FRA } }
					NOT = { tag = MLO }
				}
				add_opinion = { target = c:FRA modifier = opinion_fra_aggressive_entrance_into_italy }
			}
			every_known_country = {
				limit = {
					capital.region = region:italy_region
					NOT = { is_subject_of = c:FRA }
					is_allied_with = { target = c:FRA }
					NOT = { tag = MLO }
				}
				add_opinion = { target = c:FRA modifier = opinion_fra_allied_aggression_concerns }
			}
		}
		if = {
			limit = {
				is_allied_with = { target = c:MLO }
				c:MLO = {
					is_ai = yes
				}
			}
			remove_relation = {
				first = c:FRA
				second = c:MLO
				type = relation_type:alliance
			}
			reverse_add_opinion = { target = c:MLO modifier = opinion_fra_aggressive_