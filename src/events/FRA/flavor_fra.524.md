## 524 唯一教谕诏书

**时间范围**：1720.1.1 - 1740.1.1 （每月 20% 概率）

**触发条件**：
- 国家存在统治者。
- 国家拥有变量 `janseism_conflict_events`。
- 教宗国（`c:PAP`）存在。
- 教宗国存在统治者。
- 国家宗教为天主教。

**关键效果**：
- **选项 A：将《唯一教谕》诏书编入法律。**（历史选项）
  - 移除国家修正 `fra_jansenism_unigenitus_conflict`。
  - 若国家拥有变量 `reduced_unigenitus_implementation`，则添加国家修正 `fra_unigenitus_implementation`，持续10年。
  - 若国家拥有变量 `gallican_ire_if_implemented`，则添加国家修正 `fra_gallicans_ire`，持续10年。
  - 解锁并添加政策 `policy:unigenitus_codified`。
  - AI选择概率：80%。
- **选项 B：拒绝《唯一教谕》诏书，允许詹森主义继续存在。**
  - 若拥有国家修正 `fra_jansenism_unigenitus_conflict`，则移除之。
  - 若拥有国家修正 `fra_gallicans_allies`，则移除之。
  - 添加极端惩罚级别的宗教影响力。
  - 教宗国对本国添加观点修正 `fra_blocked_unigenitus_implementation`。
  - 若国家拥有变量 `no_unigenitus_implementation_will_grant_more_stability`，则添加极端奖励级别的稳定度。
  - AI选择概率：20%。

**背景介绍**：
《唯一教谕》是教皇克雷芒十一世于1713年发布的诏书，旨在谴责法国天主教内部的詹森主义。詹森主义强调宿命论和严格的道德准则，与耶稣会的主张相冲突，并在法国教会和知识界引发了长期而激烈的争论。此事件反映了法国王室、高卢派教会（主张法国教会自主权）与罗马教廷之间，在宗教权威和国家控制教会事务权力上的复杂博弈。

**完整事件代码**：
```txt
flavor_fra.524 = { # The Unigenitus Decree
	type = country_event
	fire_only_once = yes
 	title = flavor_fra.524.title
 	desc = flavor_fra.524.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1720.1.1
		to = 1740.1.1
		monthly_chance = 20
	}

 	trigger = {
		has_ruler = yes
		has_variable = janseism_conflict_events
		country_exists = c:PAP
		c:PAP = {
			has_ruler = yes
		}
		religion = religion:catholic
 	}

	illustration_tags = {
		10 = angry
		10 = interior
	}	

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= {
            save_scope_as = fra_ruler
        }
		c:PAP = {
        	ruler ?= {
            	save_scope_as = pap_ruler
        	}
		}
	}

 	option = { # Codified the Unigenitus bull into law.
		name = flavor_fra.524.a
		historical_option = yes
		remove_country_modifier = fra_jansenism_unigenitus_conflict
		if = {
			limit = {
				has_variable = reduced_unigenitus_implementation
			}
			add_country_modifier = { modifier = fra_unigenitus_implementation years = 10 mode = add }
		}
		if = {
			limit = {
				has_variable = gallican_ire_if_implemented
			}
			add_country_modifier = { modifier = fra_gallicans_ire years = 10 mode = add }
		}
		unlock_policy_effect = { type = unigenitus_codified }
		add_policy = policy:unigenitus_codified
		ai_chance = {
			factor = 0.8
		}
 	}

 	option = { # Reject the Unigenitus bull, and allow Jansenism to continue.
		name = flavor_fra.524.b
		if = {
			limit = {
				has_country_modifier = fra_jansenism_unigenitus_conflict
			}
			remove_country_modifier = fra_jansenism_unigenitus_conflict
		}
		if = {
			limit = {
				has_country_modifier = fra_gallicans_allies
			}
			remove_country_modifier = fra_gallicans_allies
		}
		add_religious_influence = religious_influence_extreme_penalty
		c:PAP = { add_opinion = { target = root modifier = fra_blocked_unigenitus_implementation }	}
		if = {
			limit = {
				has_variable = no_unigenitus_implementation_will_grant_more_stability
			}
			add_stability = stability_extreme_bonus
		}
		ai_chance = {
			factor = 0.2
		}
 	}

	after = {
		remove_variable = no_unigenitus_implementation_will_grant_more_stability
		remove_variable = gallican_ire_if_implemented
		remove_variable = reduced_unigenitus_implementation
		remove_variable = janseism_conflict_events
	}
}
```