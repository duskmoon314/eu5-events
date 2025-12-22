## [flavor_hab.3] 哈布斯堡的失落

**时间范围**  
1337.1.1 - 1537.1.1（每月 100% 概率）

**触发条件**  
- 国家处于和平状态（`at_war = no`）
- 国家拥有统治者（`has_ruler = yes`）
- 国家或其任何附属国**不**拥有阿拉劳地区（`location:aarau`）
- 国家拥有维也纳地区（`location:vienna`）
- 统治者的王朝为哈布斯堡王朝（`dynasty = dynasty:habsburg_dynasty`）

**关键效果**  
- **选项**：`flavor_hab.3.a`
  - 增加严重声望惩罚（`add_prestige = prestige_severe_penalty`）
  - 增加严重正统性惩罚（`add_legitimacy = legitimacy_severe_penalty`）

**背景介绍**  
该事件模拟了哈布斯堡家族在特定历史时期内，因未能控制阿拉劳地区而可能面临的声望与正统性危机。阿拉劳地区在历史上是哈布斯堡家族早期扩张与统治的重要区域之一，失去对该地的控制象征着家族影响力的削弱或领土的收缩，可能引发国内贵族的不满与统治合法性的质疑。

**完整事件代码**
```plaintext
flavor_hab.3 = { #Loss of the Habsburg
	type = country_event
	title = flavor_hab.3.title
	desc = flavor_hab.3.desc
	#historical_info = flavor_hab.3.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1337.1.1
		to = 1537.1.1
		monthly_chance = 100
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		at_war = no
		has_ruler = yes
		NOT = {
			owns = location:aarau
			any_subject_or_below = {
				owns = location:aarau
			}
		}
		owns = location:vienna
		ruler = { dynasty = dynasty:habsburg_dynasty }
	}

	option = {
		name = flavor_hab.3.a

		add_prestige = prestige_severe_penalty
		add_legitimacy = legitimacy_severe_penalty
	}
}
```