## [flavor_dan_skane_war.7] 丹麦-斯堪尼亚战争相关事件

**时间范围**  
该事件为一次性事件（`fire_only_once = yes`），无具体 `from` 和 `to` 日期限制，也无 `monthly_chance` 概率设置。

**触发条件**  
事件代码中未明确列出 `trigger` 字段，因此触发条件需由游戏引擎在特定情境下调用此事件文件决定。

**关键效果**  
- **选项 A** (`flavor_dan_skane_war.7.a`)：
  - 增加少量威望 (`add_prestige = prestige_weak_bonus`)
  - 增加少量正统性 (`add_legitimacy = legitimacy_weak_bonus`)

**背景介绍**  
此事件与丹麦和斯堪尼亚地区（历史上曾属丹麦，后归瑞典）之间的战争背景相关。事件通过贵族阶层的视角（插画与阶层效果关联）展现，可能涉及丹麦国王的决策或战争期间的政治表态，旨在巩固统治威望与合法性。

**完整事件代码**  
```plaintext
flavor_dan_skane_war.7 = {
	hide_portraits = yes
	type = country_event
	title = flavor_dan_skane_war.7.title
	desc = flavor_dan_skane_war.7.desc

	fire_only_once = yes

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:DAN = {
			ruler ?= { save_scope_as = danish_king }
		}
	}

	option = {
		name = flavor_dan_skane_war.7.a

		add_prestige = prestige_weak_bonus
		add_legitimacy = legitimacy_weak_bonus
	}
}
```