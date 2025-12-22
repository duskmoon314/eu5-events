## [flavor_swi.121] 神圣罗马帝国权威事件

**时间范围**  
事件为动态历史事件，无固定 `from` 和 `to` 日期。触发概率由游戏动态机制决定，代码中未指定 `monthly_chance`。

**触发条件**  
- 国家是神圣罗马帝国（HRE）的成员（`is_member_of_international_organization = international_organization:hre`）。

**关键效果**  
- **选项 A**（名称对应本地化键 `flavor_swi.121.a`）：
  - 使神圣罗马帝国权威值发生极端程度的惩罚性变化（`change_imperial_authority = { value = imperial_authority_extreme_penalty }`）。

**背景介绍**  
此事件涉及神圣罗马帝国内部的政治动态。作为帝国成员，国家可能面临影响整个帝国权威的重大决策或危机。事件选项直接关联到帝国权威的显著削弱，反映了帝国内部诸侯行动、外部压力或制度性挑战可能对帝国中央权威造成的严重冲击。

**完整事件代码**
```plaintext
flavor_swi.121 = {
	type = country_event
	title = flavor_swi.121.title
	desc = flavor_swi.121.desc
	historical_info = flavor_swi.120.historical_info
	major = yes
	major_trigger = {
		is_member_of_international_organization = international_organization:hre
	}
	illustration_tags = {
		10 = happy
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	option = {
		name = flavor_swi.121.a
		change_imperial_authority = { value = imperial_authority_extreme_penalty }
	}
}
```