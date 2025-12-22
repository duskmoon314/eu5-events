## flavor_fra.2101 米兰统治者伸出友谊之手

**时间范围**：1485.1.1 - 1510.1.1 (每月 10% 概率)

**触发条件**：
- 法国 (`FRA`) 未处于战争状态。
- 意大利战争 (`situation:italian_wars`) 正在进行中。
- 法国是国际组织“法国外国联盟” (`international_organization:foreign_league_france`) 的领导者。
- 米兰 (`MLO`) 满足以下所有条件：
  - 未处于战争状态。
  - 满足以下条件之一：
    - 对法国的看法 (`opinion`) 大于 100。
    - 与法国存在相互的脚本关系：联盟 (`relation_type:alliance`)。

**关键效果**：
- **选项 A：欢迎米兰的支持！** (历史选项)
  - 法国与米兰互相获得“米兰紧密关系” (`opinion_milanese_close_ties`) 看法修正。
  - 如果米兰不属于任何列出的国际组织（包括法国外国联盟、神圣罗马帝国外国联盟、伊比利亚外国联盟、意大利联盟1/2/3），则将其加入“法国外国联盟” (`international_organization:foreign_league_france`)。
  - AI选择概率：70%。
- **选项 B：同意建立友好关系，但暂不结盟**
  - **触发前提**：法国与米兰 (`MLO`) 不是盟友。
  - 法国获得少量稳定度加成 (`stability_mild_bonus`)。
  - 法国与米兰互相获得“米兰友好关系” (`opinion_milanese_cordial_ties`) 看法修正。
  - AI选择概率：25%。
- **选项 C：斯福尔扎家族与米兰的事务与法国利益不符**
  - 米兰对法国获得“被轻视的米兰” (`opinion_milan_scorned`) 看法修正。
  - 法国获得少量威望加成 (`prestige_mild_bonus`)。
  - AI选择概率：5%。

**背景介绍**：
在意大利战争期间，法国国王查理八世及其继任者路易十二试图确立对意大利半岛的影响力。米兰公国由强大的斯福尔扎家族统治，其战略位置使其成为各方势力（包括法国、神圣罗马帝国和西班牙）争夺的关键。此事件模拟了法国与米兰统治者之间可能建立的外交联系，反映了在复杂的意大利政治格局中争取盟友或保持距离的决策。

**完整事件代码**：
```pdx
flavor_fra.2101 = { # Milanese ruler Extends Friendship
	hide_portraits = yes
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.2101.t
 	desc = flavor_fra.2101.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1485.1.1
		to = 1510.1.1
		monthly_chance = 10
	}

 	trigger = {
		at_war = no
		is_situation_active = situation:italian_wars
		is_leader_of_international_organization = international_organization:foreign_league_france
		C:MLO ?= {
			at_war = no
			OR = {
				opinion = {
					target = root
					value > 100
				}
				has_mutual_scripted_relation = {
					type = relation_type:alliance
					target = root
				}
			}
		}
 	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

 	immediate = {	
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
        ruler_or_regent ?= {
            save_scope_as = ruler_fra
        }
        c:MLO = {
            ruler_or_regent ?= {
                save_scope_as = ruler_mlo
            }
        }
 	}

 	option = { # Welcome Milan's support!
		name = flavor_fra.2101.a
		historical_option = yes
		add_opinion_mutual_effect = {
			target = c:MLO
			modifier = opinion_milanese_close_ties
		}
		if = {
			limit = {
				c:MLO = {
					NOR = {
						is_member_of_international_organization = international_organization:foreign_league_hre
						is_member_of_international_organization = international_organization:foreign_league_france
						is_member_of_international_organization = international_organization:italian_league_3
						is_member_of_international_organization = international_organization:foreign_league_iberia
						is_member_of_international_organization = international_organization:italian_league_1
						is_member_of_international_organization = international_organization:italian_league_2
					}
				}
			}
			international_organization:foreign_league_france = { add_country_to_international_organization = c:MLO }
		}
		ai_chance = {
			factor = 0.7
		}
 	}

 	option = { # Agree to a cordial relationship but short of an alliance
		trigger = {
			NOT = { is_allied_with = { target = c:MLO } }
		}
		name = flavor_fra.2101.b
		add_stability = stability_mild_bonus
		add_opinion = { target = c:MLO modifier = opinion_milanese_cordial_ties }
		reverse_add_opinion = { target = c:MLO modifier = opinion_milanese_cordial_ties }
		ai_chance = {
			factor = 0.25
		}
 	}

 	option = { # Sforza and Milanese affairs do not align with France
		name = flavor_fra.2101.c
		reverse_add_opinion = { target = c:MLO modifier = opinion_milan_scorned }
		add_prestige = prestige_mild_bonus
		ai_chance = {
			factor = 0.05
		}
 	}
}
```