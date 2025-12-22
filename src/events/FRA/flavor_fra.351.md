## flavor_fra.351 统治者皈依加尔文宗

**时间范围**：1537.1.1 - 1637.1.1（每月 5% 概率触发）

**触发条件**：
- 国家正处于 `french_wars_religion` 灾难中。
- 国家拥有统治者。
- 国家未处于战争状态。
- 宗教 `calvinist` 已启用。
- 国家人口中，加尔文宗信徒的比例达到或超过 10%。

**关键效果**：
- **选项 A：加尔文宗的理想令人着迷**
  - **历史选项**：是
  - 统治者获得特质 `tolerant`。
  - 统治者改变宗教为 `calvinist`。
  - 获得自定义提示：`ruler_may_improve_relations_with_calvinist_nations`。
  - 正统性小幅下降。
  - 阶层 `clergy_estate` 的满意度大幅下降。
  - AI 选择权重：50%

- **选项 B：让议会谴责他的皈依**
  - 统治者获得特质 `tolerant`。
  - 统治者改变宗教为 `calvinist`。
  - 设置变量 `council_may_demand_reconversion` 为 1。
  - 获得自定义提示：`council_will_condemn_but_continue_rule`。
  - 正统性小幅下降。
  - 稳定度小幅下降。
  - 阶层 `clergy_estate` 的满意度小幅上升。
  - AI 选择权重：20%

- **选项 C：国王必须立即重新皈依！**
  - 获得自定义提示：`avoid_risks_of_a_calvinist_ruler`。
  - 显示为提示的效果：
    - 统治者改变宗教为 `catholic`。
    - 统治者行政能力 -10。
    - 统治者外交能力 -10。
  - 隐藏效果：
    - 统治者行政能力 -10。
    - 统治者外交能力 -10。
  - 正统性大幅下降。
  - 稳定度大幅下降。
  - AI 选择权重：30%

**背景介绍**：
此事件模拟了16至17世纪法国宗教战争期间，法国君主面临是否皈依新教（加尔文宗）的关键抉择。当时，加尔文宗在法国贵族和平民中迅速传播，与天主教势力形成尖锐对立。君主的个人信仰选择不仅关乎其灵魂救赎，更会深刻影响国内政治平衡、贵族忠诚度以及国际关系，可能加剧或缓和国内宗教冲突的局势。

**完整事件代码**：
```plaintext
flavor_fra.351 = { # <Ruler> converts to Calvinism
	type = country_event
	fire_only_once = yes

 	title = flavor_fra.351.title
 	desc = flavor_fra.351.desc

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
		religion:calvinist = { is_religion_enabled = yes }
		"religion_percentage_in_country(religion:calvinist)" >= 0.10
 	}

	illustration_tags = {
		10 = angry
		10 = interior
	}	

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = ruler_fra
		}
	}

 	option = { # The ideals of Calvinism are captivating
		name = flavor_fra.351.a
		historical_option = yes
		ruler ?= {
			add_trait = trait:tolerant
			change_character_religion = religion:calvinist
		}
		custom_tooltip = ruler_may_improve_relations_with_calvinist_nations
		add_legitimacy = legitimacy_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_extreme_penalty
		}
		ai_chance = {
			factor = 0.5
		}
 	}

 	option = { # Have the council condemn his conversion
		name = flavor_fra.351.b
		ruler ?= {
			add_trait = trait:tolerant
			change_character_religion = religion:calvinist
		}
		set_variable = { name = council_may_demand_reconversion value = 1 }
		custom_tooltip = council_will_condemn_but_continue_rule
		add_legitimacy = legitimacy_mild_penalty
		add_stability = stability_mild_penalty
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}
		ai_chance = {
			factor = 0.2
		}
 	}

 	option = { # The King must reconvert immediately!
		name = flavor_fra.351.c
		custom_tooltip = avoid_risks_of_a_calvinist_ruler
		show_as_tooltip = {
			ruler ?= {
				change_character_religion = religion:catholic
				add_adm = -10
				add_dip = -10
			}
		}
		hidden_effect = {
			ruler ?= {
				add_adm = -10
				add_dip = -10
			}
		}
		add_legitimacy = legitimacy_severe_penalty
		add_stability = stability_severe_penalty
		ai_chance = {
			factor = 0.3
		}
 	}
}
```