## [flavor_hab.11] AEIOU

**时间范围**  
1430.1.1 - 1460.1.1（每月 2% 概率触发）

**触发条件**  
- 国家为神圣罗马帝国（HRE）的领导者
- 国家拥有统治者
- 统治者的外交能力（dip）≥ 60

**关键效果**  
- **选项 A**（`flavor_hab.11.a`）：
  - 获得大量威望（`prestige_severe_bonus`）
  - 获得大量正统性（`legitimacy_severe_bonus`）

**背景介绍**  
该事件反映了15世纪中叶哈布斯堡王朝在神圣罗马帝国中的地位巩固过程。AEIOU是哈布斯堡家族的著名格言缩写，常被解释为“奥地利注定统治世界”（Austriae est imperare orbi universo）或类似含义，象征着其统治的合法性与扩张野心。事件发生在1430年至1460年间，正值哈布斯堡逐步加强对帝国控制的关键时期，通过外交手段提升自身威望与正统性，为后续的帝国霸权奠定基础。

**完整事件代码**
```plaintext
flavor_hab.11 = { #AEIOU
	type = country_event
	title = flavor_hab.11.title
	desc = flavor_hab.11.desc
	historical_info = flavor_hab.11.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1430.1.1
		to = 1460.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		ruler = {
			save_scope_as = target_ruler
		}
	}

	trigger = {
		is_leader_of_international_organization = international_organization:hre
		has_ruler = yes
		ruler = {
			dip >= 60
		}
	}

	option = {
		name = flavor_hab.11.a

		add_prestige = prestige_severe_bonus
		add_legitimacy = legitimacy_severe_bonus
	}
}
```