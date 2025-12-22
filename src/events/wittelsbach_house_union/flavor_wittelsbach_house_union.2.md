## [flavor_wittelsbach_house_union.2] 帕维亚条约（普法尔茨事件）

**时间范围**：1337年1月1日 - 1346年1月1日，每月 100% 概率触发

**触发条件**：
- 本国统治者属于维特尔斯巴赫王朝 (`dynasty:wittelsbach_dynasty`)。
- 国家 `PAL`（普法尔茨）的统治者属于维特尔斯巴赫王朝。
- 存在全局变量 `wittelsbach_treaty_pavia_undecided`。

**关键效果**：
- **选项 A (历史选项)**：
  - 对 `UBV` 国家添加外交意见修正 `careful_diplomatic_manouvering`。
  - 移除全局变量 `wittelsbach_treaty_pavia_undecided`。
- **选项 B**：
  - 国家稳定性遭受严重惩罚 (`stability_severe_penalty`)。
  - 在 `UBV` 国家的首都施加敌对情绪 (`antagonism_pressed_claim`)，强度为15。
  - 国家正统性遭受严重惩罚 (`legitimacy_severe_penalty`)。
  - 获得对 `UBV` 国家的吞并宣战理由 (`casus_belli:cb_annex`)。
  - 移除全局变量 `wittelsbach_treaty_pavia_undecided` 和 `wittelsbach_treaty_pavia_yes`。

**背景介绍**：
该事件模拟了14世纪中叶维特尔斯巴赫家族内部关于《帕维亚条约》的争议。该条约旨在解决家族内部对巴伐利亚和普法尔茨领地的继承权划分问题。作为维特尔斯巴赫家族的重要分支，普法尔茨选侯国面临选择：是接受条约安排，维持家族内部和平；还是拒绝条约，以武力主张更广泛的继承权，但这将引发内部冲突并动摇统治的合法性。

**完整事件代码**：
```txt
flavor_wittelsbach_house_union.2 = { #Palatinate Event for Treaty of Pavia
	hide_portraits = yes
	type = country_event
	title = flavor_wittelsbach_house_union.2.title
	desc = flavor_wittelsbach_house_union.2.desc
	historical_info = flavor_wittelsbach_house_union.1.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = PAL
		from = 1337.1.1
		to = 1346.1.1
		monthly_chance = 100
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		ruler ?= {
			save_scope_as = target_ruler
		}
		c:UBV.ruler ?= {
			save_scope_as = target_character
		}
	}

	trigger = {
		ruler.dynasty ?= dynasty:wittelsbach_dynasty
		c:PAL = {
			ruler.dynasty ?= dynasty:wittelsbach_dynasty
		}
		has_global_variable = wittelsbach_treaty_pavia_undecided
	}

	option = {
		name = flavor_wittelsbach_house_union.2.a
		historical_option = yes

		custom_tooltip = flavor_wittelsbach_house_union.1.a.tt
		add_opinion = {
			target = c:UBV
			modifier = careful_diplomatic_manouvering
		}
		remove_global_variable = wittelsbach_treaty_pavia_undecided
	}

	option = {
		name = flavor_wittelsbach_house_union.2.b

		add_stability = stability_severe_penalty
		drop_antagonism_bomb = {
			target = c:UBV.capital
			modifier = antagonism_pressed_claim
			value = 15
		}
		add_legitimacy = legitimacy_severe_penalty
		add_casus_belli =  { type = casus_belli:cb_annex target = c:UBV }
		remove_global_variable = wittelsbach_treaty_pavia_undecided
		remove_global_variable = wittelsbach_treaty_pavia_yes
	}
}
```