## 353 枢密院要求改宗

**时间范围**：1537.1.1 - 1637.1.1（每月 5% 概率）

**触发条件**：
- 国家正在经历灾难 `french_wars_religion`（法国宗教战争）。
- 国家拥有统治者。
- 国家未处于战争状态。
- 统治者的宗教是 `calvinist`（加尔文宗）。
- 国家拥有变量 `council_may_demand_reconversion`。

**关键效果**：
- **选项 A：是时候让 <ruler> 回归天主教信仰了**
  - **历史选项**：是
  - 增加 `legitimacy_mild_bonus`（少量正统性）。
  - 增加 `religious_influence_weak_bonus`（少量宗教影响力）。
  - 为 `clergy_estate`（教士阶层）增加 `estate_satisfaction_mild_bonus`（少量满意度）。
  - 为 `nobles_estate`（贵族阶层）增加 `estate_satisfaction_mild_bonus`（少量满意度）。
  - 统治者改变宗教为 `catholic`（天主教）。
  - AI 选择概率：65%。

- **选项 B：<ruler> 的个人信仰利大于弊**
  - 减少 `prestige_mild_penalty`（少量威望）。
  - 增加 `stability_mild_bonus`（少量稳定度）。
  - 为 `clergy_estate`（教士阶层）减少 `estate_satisfaction_mild_penalty`（少量满意度）。
  - 为 `nobles_estate`（贵族阶层）减少 `estate_satisfaction_mild_penalty`（少量满意度）。
  - AI 选择概率：35%。

**背景介绍**：
此事件模拟了法国宗教战争期间，当信奉加尔文宗的君主（如亨利四世）在位时，国内强大的天主教势力（尤其是教士和贵族阶层）向其施加压力，要求其放弃新教信仰、重新皈依天主教的场景。这是一个关键的宗教与政治抉择，关乎国内稳定、君主正统性以及各阶层的关系。

**代码块**：
```plaintext
flavor_fra.353 = { # Council Demands Conversion # Henry IV reconversion
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.353.title
 	desc = flavor_fra.353.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1537.1.1
		to = 1637.1.1
		monthly_chance = 5
	}

 	trigger = {
		any_active_disaster = { disaster_type = disaster_type:french_wars_religion }
		has_ruler = yes
		at_war = no
		ruler = { religion = religion:calvinist }
		has_variable = council_may_demand_reconversion
 	}

	illustration_tags = {
		10 = angry
		10 = interior
	}	

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = ruler_fra
		}
	}

 	option = { # It is time <ruler> returns to the Catholic faith
		name = flavor_fra.353.a
		historical_option = yes
		add_legitimacy = legitimacy_mild_bonus
		add_religious_influence = religious_influence_weak_bonus
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
		ruler ?= {
			change_character_religion = religion:catholic
		}
		ai_chance = {
			factor = 0.65
		}
 	}

 	option = { # <ruler>'s personal faith has been more a benefit than hinderance
		name = flavor_fra.353.b
		add_prestige = prestige_mild_penalty
		add_stability = stability_mild_bonus
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_penalty
		}
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_mild_penalty
		}
		ai_chance = {
			factor = 0.35
		}
 	}
}
```