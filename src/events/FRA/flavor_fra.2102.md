## flavor_fra.2102 米兰请求援助对抗那不勒斯

### 时间范围
**1488.1.1 - 1510.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
- 法国（FRA）**未处于战争状态**。
- 法国**拥有统治者**。
- 法国拥有变量 `france_italian_interests`。
- 法国与米兰（c:MLO）**处于同盟关系**。
- 法国**未拥有**变量 `nap_fra_event_fired`。
- 米兰（c:MLO）满足以下条件之一：
  - 拥有统治者。
  - 拥有摄政王。
- 那不勒斯（c:NAP）满足以下所有条件：
  - 满足以下条件之一：
    - 拥有统治者。
    - 拥有摄政王。
  - 是以下任一国际组织的成员，且该组织**不包含**米兰（c:MLO）：
    - `international_organization:foreign_league_france`
    - `international_organization:foreign_league_hre`
    - `international_organization:foreign_league_iberia`
    - `international_organization:italian_league_3`
    - `international_organization:italian_league_2`
    - `international_organization:italian_league_1`

### 关键效果
**选项一：响应斯福尔扎的呼吁，主张我们对那不勒斯的合法权利！**
- **历史选项**
- 在那不勒斯首都制造“敌对情绪炸弹”，使用 `antagonism_pressed_claim` 修正，数值为 **15**。
- 获得针对那不勒斯（c:NAP）的 `casus_belli:cb_claim_throne`（宣称王位）宣战理由，关联角色为法国统治者。
- 那不勒斯对法国获得 `fra_claimed_naples` 观点修正。
- 米兰对法国获得 `opinion_came_to_our_aid_mlo` 观点修正。
- AI 选择概率：**65%**

**选项二：我们与斯福尔扎的盟约纯粹是防御性的**
- 在那不勒斯首都制造“敌对情绪炸弹”，使用 `antagonism_renounced_claim` 修正，数值为 **-2**。
- 那不勒斯对法国获得 `opinion_ignored_our_ambitions` 观点修正。
- 米兰对法国获得 `opinion_declined_invasion_of_naples` 观点修正。
- AI 选择概率：**10%**

**选项三：斯福尔扎和那不勒斯的野心与法国无关**
- 获得 `prestige_mild_penalty`（轻度威望惩罚）。
- 获得 `stability_mild_bonus`（轻度稳定度奖励）。
- 那不勒斯对法国获得 `opinion_ignored_our_ambitions` 观点修正。
- 米兰对法国获得 `opinion_abandoned_us_mlo` 观点修正。
- 如果法国与米兰处于同盟关系，则**解除该同盟**。
- AI 选择概率：**25%**

### 背景介绍
在15世纪末至16世纪初的意大利战争前夕，法国与米兰的斯福尔扎家族结成了同盟。那不勒斯王国是意大利半岛上的一个重要势力，其王位继承问题长期存在争议。法国国王查理八世及其继任者对那不勒斯王位拥有历史宣称。当米兰的统治者（斯福尔扎家族）因那不勒斯加入某些排斥米兰的国际联盟而感到威胁，并向其法国盟友求援时，法国面临一个关键抉择：是抓住机会介入意大利事务并主张其对那不勒斯的权利，还是保持克制，专注于国内事务。

### 完整事件代码
```pdx
flavor_fra.2102 = { # Milan requests aid against Naples
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.2102.t
 	desc = flavor_fra.2102.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1488.1.1
		to = 1510.1.1
		monthly_chance = 10
	}

 	trigger = {
		at_war = no
		has_ruler = yes
		has_variable = france_italian_interests
		is_allied_with = { target = c:MLO }
		NOT = { has_variable = nap_fra_event_fired }
		c:MLO ?= {
			OR = {
				has_ruler = yes
				has_regent = yes
			}
		}
		c:NAP ?= {
			OR = {
				has_ruler = yes
				has_regent = yes
			}
			any_international_organizations_member_of = {
				OR = {
					this = international_organization:foreign_league_france
					this = international_organization:foreign_league_hre
					this = international_organization:foreign_league_iberia
					this = international_organization:italian_league_3
					this = international_organization:italian_league_2
					this = international_organization:italian_league_1
				}
				NOT = { has_member = c:MLO }
			}
		}
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}	

 	immediate = {	
		event_illustration_estate_background_effect = { background = estate_type:nobles_estate }
		set_variable = { name = nap_fra_event_fired value = 1 }
        ruler ?= {
            save_scope_as = ruler_fra
        }
        c:MLO = {
            ruler ?= {
                save_scope_as = ruler_mlo
            }
        }
        c:NAP = {
            ruler ?= {
                save_scope_as = ruler_nap
            }
        }
 	}

 	option = { # Answer Sforza calls, as press our rightful claims to Naples!
		name = flavor_fra.2102.a
		historical_option = yes
		drop_antagonism_bomb = {
			target = c:NAP.capital
			modifier = antagonism_pressed_claim
			value = 15
		}
		add_casus_belli = {
			target = c:NAP
			type = casus_belli:cb_claim_throne
			character = scope:ruler_fra
		}
		add_opinion = { target = c:NAP modifier = fra_claimed_naples }
		add_opinion = { target = c:MLO modifier = opinion_came_to_our_aid_mlo }
		ai_chance = {
			factor = 0.65
		}
 	}

 	option = { # Our pact with Sforza remains purely a defensive one
		name = flavor_fra.2102.b
		drop_antagonism_bomb = {
			target = c:NAP.capital
			modifier = antagonism_renounced_claim
			value = -2
		}
		add_opinion = { target = c:NAP modifier = opinion_ignored_our_ambitions }
		add_opinion = { target = c:MLO modifier = opinion_declined_invasion_of_naples }
		ai_chance = {
			factor = 0.1
		}
 	}

 	option = { # Sforza and the ambitions of Naples are not the concerns of France
		name = flavor_fra.2102.c
		add_prestige = prestige_mild_penalty
		add_stability = stability_mild_bonus
		add_opinion = { target = c:NAP modifier = opinion_ignored_our_ambitions }
		add_opinion = { target = c:MLO modifier = opinion_abandoned_us_mlo }
		if = {
			limit = {
				is_allied_with = { target = c:MLO }
			}
			remove_relation = {
				first = c:FRA
				second = c:MLO
				type = relation_type:alliance
			}
		}
		ai_chance = {
			factor = 0.25
		}
 	}
}
```