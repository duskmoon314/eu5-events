## flavor_fra.501 绝对主义君主的遗产

**时间范围**：1731.1.1 - 1790.1.1（每月 10% 概率触发）

**触发条件**：
- 国家拥有君主。
- 政府类型为君主制。
- 国家拥有变量 `enable_sun_king_successor_events`。
- 当前君主 **不** 拥有特质 `the_sun_king_bonus`。

**关键效果**：
- **选项 A：维持新的现状**
  - 为君主 `fra_ruler` 增加 3 行政、3 外交、3 军事点数。
  - 贵族阶层与市民阶层满意度小幅下降。
  - AI 选择概率因子：0.5

- **选项 B：将部分权力归还给阶层**
  - 国家威望小幅下降。
  - 国家获得修正 `fra_yielded_absolutist_power`，持续 15 年。
  - 贵族阶层与市民阶层满意度小幅上升。
  - AI 选择概率因子：0.3

- **选项 C：强化绝对主义理想**（触发条件：君主拥有特质 `fra_sun_king_successor_absolutist`）
  - 为君主 `fra_ruler` 增加 5 行政、5 外交、5 军事点数。
  - 国家获得修正 `fra_strengthen_absolutist_grip`，持续 15 年。
  - 贵族阶层与市民阶层满意度小幅下降。
  - AI 选择概率因子：0.8

**背景介绍**：
在路易十四“太阳王”的长期统治结束后，法国面临着如何继承其强大中央集权与绝对君主制遗产的抉择。新任君主需要在维持王权集中、安抚国内各阶层势力或进一步强化绝对主义统治之间做出选择，这将深刻影响法国未来的政治走向与社会稳定。

**完整事件代码**：
```pdx
flavor_fra.501 = { # The Absolutist Legacy of <fra_ruler>
	type = country_event
	fire_only_once = yes
 	title = flavor_fra.501.title
 	desc = flavor_fra.501.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1731.1.1
		to = 1790.1.1
		monthly_chance = 10
	}

 	trigger = {
		has_ruler = yes
		government_type = government_type:monarchy
		has_variable = enable_sun_king_successor_events
		ruler ?= {
			NOT = { has_character_modifier = the_sun_king_bonus }
		}
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}	

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		ruler ?= {
            save_scope_as = fra_ruler
        }
		previous_ruler ?= {
			save_scope_as = previous_ruler
		}
	}

 	option = { # Maintain the new Status Quo
		name = flavor_fra.501.a
		scope:fra_ruler = {
			add_adm = 3
			add_dip = 3
			add_mil = 3
        }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_penalty }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_penalty }
		ai_chance = {
			factor = 0.5
		}
 	}

 	option = { # Concede some power back to the Estates
		name = flavor_fra.501.b
		add_prestige = prestige_mild_penalty
		add_country_modifier = { modifier = fra_yielded_absolutist_power years = 15 mode = add }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
		ai_chance = {
			factor = 0.3
		}
 	}

 	option = { # Reinforce Absolutist Ideals
		trigger = {
			ruler = {
				has_character_modifier = fra_sun_king_successor_absolutist
			}
		}
		name = flavor_fra.501.c
		scope:fra_ruler = {
			add_adm = 5
			add_dip = 5
			add_mil = 5
        }
		add_country_modifier = { modifier = fra_strengthen_absolutist_grip years = 15 mode = add }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		ai_chance = {
			factor = 0.8
		}
 	}

	after = {
		remove_variable = enable_sun_king_events
	}
}
```