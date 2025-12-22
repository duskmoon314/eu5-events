## flavor_kor.38 王室继承危机

**时间范围**：1390.1.1 - 1425.1.1，每月 5% 概率触发

**触发条件**：
- 当前统治者拥有王朝。
- 继承人年龄大于等于18岁。
- 存在至少一位与统治者同王朝、年龄大于等于18岁、非女性、非继承人且非统治者的男性角色。
- 国家稳定度小于等于50。

**关键效果**：
- **选项 A**：
  - 国家稳定度遭受严重惩罚。
  - 原继承人获得“被禁止成为统治者”修正（永久）。
  - 一位符合条件的同王朝男性角色获得“朝鲜野心继承人”修正（永久）。

- **选项 B**：
  - 一位符合条件的同王朝男性角色获得“被禁止成为统治者”修正（永久）。
  - 原继承人获得“朝鲜合法继承人”修正（永久）。

**背景介绍**：
此事件模拟了朝鲜王朝早期（1390年至1425年间）可能出现的王室继承危机。当国家稳定度较低时，成年的、与统治者同宗的其他男性王室成员可能对王位继承构成挑战，迫使统治者在支持法定继承人或支持其他有野心的宗室成员之间做出抉择，这一内部斗争将直接影响王朝的稳定与延续。

**完整事件代码**：
```pdx
flavor_kor.38 = {
	type = country_event
	title = flavor_kor.38.title
	desc = flavor_kor.38.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KOR
		from = 1390.1.1
		to = 1425.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	trigger = {
		ruler ?= {
			has_dynasty = yes
		}
		heir ?= {
			age_in_years >= 18
		}
		any_character = {
			dynasty ?= root.ruler.dynasty
			age_in_years >= 18
			is_female = no
			is_heir = no
			is_ruler = no
		}
		stability <= 50
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_character = {
			limit = {
				dynasty ?= root.ruler.dynasty
				age_in_years >= 18
				is_female = no
				is_heir = no
				is_ruler = no
			}
			save_scope_as = target_character
		}
		heir = {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_kor.38.a

		ai_chance = {
			factor = 0.5
		}

		add_stability = stability_severe_penalty

		scope:target_character2 = {
			add_character_modifier = {
				mode = replace
				modifier = blocked_from_being_ruler
				years = -1
			}
		}
		scope:target_character = {
			add_character_modifier = {
				mode = replace
				modifier = kor_ambitious_heir
				years = -1
			}
		}
	}

	option = {
		name = flavor_kor.38.b

		ai_chance = {
			factor = 0.5
		}

		scope:target_character = {
			add_character_modifier = {
				mode = replace
				modifier = blocked_from_being_ruler
				years = -1
			}
		}
		scope:target_character2 = {
			add_character_modifier = {
				mode = replace
				modifier = kor_rightful_heir
				years = -1
			}
		}
	}
}
```