## flavor_flo.47 美第奇统治者的黄金时代

**时间范围**：1400.1.1 - 1450.12.30（每月 25% 概率触发）

**触发条件**：
- 美第奇王朝 (`medici_dynasty`) 存在。
- 当前统治者：
  - 拥有王朝。
  - 属于美第奇王朝。
  - 总能力值 (`total_abilities`) 不低于 210。
- 国家厌战度 (`war_exhaustion`) 不高于 1。
- 国家总债务 (`total_debt`) 不高于 0.1。

**关键效果**：
- **选项 A (flavor_flo.47.a)**：
  - **触发条件**：统治者行政能力 (`adm`) 不低于 70。
  - **效果**：为统治者添加永久性的行政增益修正 (`golden_age_florence_adm_modifier`)。
- **选项 B (flavor_flo.47.b)**：
  - **触发条件**：统治者外交能力 (`dip`) 不低于 70。
  - **效果**：为统治者添加永久性的外交增益修正 (`golden_age_florence_dip_modifier`)。
- **选项 C (flavor_flo.47.c)**：
  - **触发条件**：统治者军事能力 (`mil`) 不低于 70。
  - **效果**：为统治者添加永久性的军事增益修正 (`golden_age_florence_mil_modifier`)。
- **选项 D (flavor_flo.47.d)**：
  - **效果**：为统治者添加永久性的均衡增益修正 (`golden_age_florence_balanced_modifier`)。

**背景介绍**：
该事件模拟了15世纪上半叶，佛罗伦萨共和国（或其继承者托斯卡纳）在美第奇家族杰出统治者领导下的“黄金时代”。美第奇家族通过银行业积累巨大财富，并以其对艺术、人文和科学的慷慨赞助而闻名，推动了文艺复兴的繁荣。当一位能力出众的美第奇统治者掌权，且国家处于和平、财政稳定的有利环境时，便可能开启一个政治稳定、文化昌盛和经济发展的时期。

**完整事件代码**：
```pdx
flavor_flo.47 = { #The Age of [target_character.GetNameWithNoTooltip] (Event for your "Cosimo" ruler)
	type = country_event
	title = flavor_flo.47.title
	desc = flavor_flo.47.desc
	fire_only_once = yes

	dynamic_historical_event = {
		tag = FLO
		tag = TUS
		from = 1400.1.1
		to = 1450.12.30
		monthly_chance = 25
	}

	trigger = {
		dynasty_exists = medici_dynasty
		ruler ?= {
			has_dynasty = yes
			dynasty = dynasty:medici_dynasty
			total_abilities >= 210
		}
		war_exhaustion <= 1
		total_debt <= 0.1
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = target_character
			set_variable = golden_age_medici_variable
		}
		capital = { save_scope_as = target_location }
	}

	option = {
		name = flavor_flo.47.a

		trigger = {
			ruler ?= {
				adm >= 70
			}
		}

		ruler = {
			add_character_modifier = {
				modifier = golden_age_florence_adm_modifier
				months = -1
				mode = add
			}
		}
	}

	option = {
		name = flavor_flo.47.b

		trigger = {
			ruler ?= {
				dip >= 70
			}
		}

		ruler = {
			add_character_modifier = {
				modifier = golden_age_florence_dip_modifier
				months = -1
				mode = add
			}
		}
	}

	option = {
		name = flavor_flo.47.c

		trigger = {
			ruler ?= {
				mil >= 70
			}
		}

		ruler = {
			add_character_modifier = {
				modifier = golden_age_florence_mil_modifier
				months = -1
				mode = add
			}
		}
	}

	option = {
		name = flavor_flo.47.d

		ruler = {
			add_character_modifier = {
				modifier = golden_age_florence_balanced_modifier
				months = -1
				mode = add
			}
		}
	}
}
```