## flavor_eng.14 英法百年战争期间的教会税收

**时间范围**：1337.1.1 - 1500.1.1（每月 1% 概率）

**触发条件**：
- 国家为英格兰（ENG）或大不列颠（GBR）。
- 正在与法国（FRA）处于战争状态。
- 本国宗教为天主教。
- 法国（FRA）的宗教为天主教。

**关键效果**：
- **选项 A (flavor_eng.14.a)**：将资金导向教会
  - 执行 `country_eng_14_effect`。
  - 教士阶层满意度获得两次“严重增益”。
  - 向教士阶层转移相当于本国3个月贸易与税收总收入的金币。
- **选项 B (flavor_eng.14.b)**：将资金导向济贫院
  - 执行 `country_eng_14_effect`。
  - 农民阶层满意度获得一次“严重增益”。
  - 社会价值观“个人主义 vs 集体主义”向右移动（倾向于集体主义）。
- **选项 C (flavor_eng.14.c)**：挪用资金（历史选项）
  - 执行 `country_eng_14_effect`。
  - 教士阶层满意度获得一次“严重惩罚”。
  - 获得相当于3倍规模的金币。

**背景介绍**：
此事件模拟了英法百年战争期间，英格兰王国面临的一个典型困境：如何为漫长而昂贵的战争筹措资金。战争给国家财政带来了巨大压力，而作为社会重要组成部分的教会，既拥有大量财富，也承担着精神与慈善职能。统治者需要在向富有的教士阶层征税、将资金用于社会救济以维持稳定，或直接挪用资金以解燃眉之急之间做出选择。这些决策不仅影响战争进程，也深刻塑造了国内各阶层的关系与社会价值观的走向。

**完整事件代码**：
```pdx
flavor_eng.14 = {
	hide_portraits = yes
	type = country_event
	title = flavor_eng.14.title
	desc = flavor_eng.14.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1337.1.1
		to = 1500.1.1
		monthly_chance = 1
	}

	trigger = {

		is_at_war_with = c:FRA

		religion = religion:catholic

		c:FRA = { religion = religion:catholic }

	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		c:FRA = { save_scope_as = france }

	}

	# Redirect to the clergy
	option = {
		name = flavor_eng.14.a

		country_eng_14_effect = yes

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
			value = estate_satisfaction_severe_bonus
		}

		add_gold_to_estate = {
			estate_type = estate_type:clergy_estate
			value = { value = root.monthly_income_trade_and_tax multiply = 3 }
		}

	}

	# Redirect to poor houses
	option = {
		name = flavor_eng.14.b

		country_eng_14_effect = yes

		add_estate_satisfaction = { type = estate_type:peasants_estate
			value = estate_satisfaction_severe_bonus
		}

		change_societal_value = {
			type = individualism_vs_communalism
			value = societal_value_move_to_right
		}

	}

	# siphon
	option = {
		name = flavor_eng.14.c
		historical_option = yes

		country_eng_14_effect = yes

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_penalty
		}

		change_gold_effect = { scale = 3 }

	}

	historical_info = flavor_eng.14.historical_info

}
```