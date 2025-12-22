## flavor_chi.2006 朝贡使团觐见

**时间范围**：无明确 `from` 和 `to` 日期，为动态事件。无 `monthly_chance` 概率设置。

**触发条件**：
- 事件通过 `set_chinese_expedition_scopes = yes` 设置相关作用域后触发，具体前置条件由游戏系统决定。

**关键效果**：
- **选项 A (flavor_chi.2006.a)**：
  - 花费金钱：`change_gold_effect = { scale = -3 }`
  - 使团发起者 (`scope:expedition_initiator`) 对本国 (`ROOT`) 增加 `chi_gifts_from_subject` 好感度修正。
  - 执行 `increase_opinion_of_expedition = yes` 效果。
- **选项 B (flavor_chi.2006.gift)**：
  - **触发条件**：满足以下任一条件：
    - `exceptional_gift_cloves_trigger = yes` (拥有丁香珍礼)
    - `exceptional_gift_giraffe_trigger = yes` (拥有长颈鹿珍礼)
    - `exceptional_gift_persian_blue_trigger = yes` (拥有波斯蓝珍礼)
  - 使团发起者 (`scope:expedition_initiator`) 对本国 (`ROOT`) 增加三倍效果的 `chi_gifts_from_subject` 好感度修正。
  - 执行 `give_exceptional_gift = yes` 效果 (献上珍礼)。
  - 执行 `increase_opinion_of_expedition_greatly = yes` 效果。
- **选项 C (flavor_chi.2006.b)**：
  - 获得严重声望惩罚：`add_prestige = prestige_severe_penalty`

**背景介绍**：
此事件模拟了外国朝贡使团抵达朝廷请求觐见的场景。作为天朝上国，皇帝需要决定如何接待这些远道而来的使者，是慷慨赏赐以彰显国威，还是献上稀世珍宝以取悦龙颜，抑或是冷漠对待有损声望。不同的选择将直接影响朝贡国对中央王朝的忠诚与看法。

**完整事件代码**：
```pdx
flavor_chi.2006 = {
	type = country_event
	title = flavor_chi.2006.title
	desc = flavor_chi.2006.desc

	illustration_tags = {
		10 = exterior
		10 = regular
	}

	immediate = {
		set_chinese_expedition_scopes = yes
		if = {
			limit = {
				is_ai = no
			}
			event_illustration_poptype_background_effect = { background = pop_type:nobles }
			scope:expedition_initiator = {
				event_illustration_poptype_foreground_effect = { foreground = pop_type:soldiers }
			}
		}
		
	}

	option = {
		name = flavor_chi.2006.a

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_positive_ai_weight
				}
			}
		}
		
		change_gold_effect = { scale = -3 }
		scope:expedition_initiator = {
			add_opinion = {
				modifier = chi_gifts_from_subject
				target = ROOT
			}
		}

		increase_opinion_of_expedition = yes
	}

	option = {
		name = flavor_chi.2006.gift
		
		trigger = {
			OR = {
				exceptional_gift_cloves_trigger = yes
				exceptional_gift_giraffe_trigger = yes
				exceptional_gift_persian_blue_trigger = yes
			}
		}

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_very_positive_ai_weight
				}
			}
		}

		scope:expedition_initiator = {
			add_opinion = {
				modifier = chi_gifts_from_subject
				target = ROOT
				scale = 3
			}
		}
		give_exceptional_gift = yes

		increase_opinion_of_expedition_greatly = yes
	}

	option = {
		name = flavor_chi.2006.b

		ai_chance = {
			factor = 100
			modifier = {
				factor = {
					value = 1
					multiply = chinese_expedition_neutral_ai_weight
				}
			}
		}
		
		add_prestige = prestige_severe_penalty
	}

	after = {
		visitation_event_pulse = yes
	}
}
```