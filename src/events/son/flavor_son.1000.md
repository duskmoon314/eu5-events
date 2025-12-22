## flavor_son.1000 索宁克朝圣之旅

**时间范围**：1500.1.1 - 1550.1.1（每月 5% 概率触发）

**触发条件**：
- 国家标签为 `SON`（索宁克）。
- 国家年黄金收入不低于 200。

**关键效果**：
- **选项 A (`flavor_son.1000.a`)**
  - 花费 4000 金币。
  - 设置变量 `hajj_money` 为 4000。
  - 15 天后静默触发事件 `flavor_son.1001`。
- **选项 B (`flavor_son.1000.b`)**
  - 花费 1000 金币。
  - 设置变量 `hajj_money` 为 1000。
  - 15 天后静默触发事件 `flavor_son.1001`。
- **选项 C (`flavor_son.1000.c`)**
  - 花费 500 金币。
  - 设置变量 `hajj_money` 为 500。
  - 15 天后静默触发事件 `flavor_son.1001`。
- **选项 D (`flavor_son.1000.d`)**
  - 不进行朝圣。
  - 社会价值观向“神秘主义 vs. 法学”的“神秘主义”方向轻微移动。
  - 显示自定义提示 `son_no_hajj_tt`。

**背景介绍**：
该事件模拟了16世纪早期西非索宁克帝国（SON）统治者面临的一项重大宗教与财政决策：是否资助一次前往麦加的朝圣（哈吉）。朝圣是伊斯兰教五大功课之一，对于西非的穆斯林统治者而言，这不仅是一项宗教义务，也是彰显其虔诚、威望以及与更广阔伊斯兰世界联系的重要方式。事件提供了多种预算选项，反映了统治者需要在展示虔诚与维持国库稳定之间做出权衡。选择不朝圣则可能在国内强化更偏向本土神秘主义的社会价值观。

**完整事件代码**：
```txt
flavor_son.1000 = {
	type = country_event

	title = flavor_son.1000.title
	desc = flavor_son.1000.desc
	historical_info = flavor_son.1000.historical_info

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SON
		from = 1500.1.1
		to = 1550.1.1
		monthly_chance = 5
	}

	trigger = {
		yearly_gold >= 200
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		character:mal_musa_keita = {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_son.1000.a

		add_gold = -4000

		custom_tooltip = son_begin_hajj_tt

		hidden_effect = {
			set_variable = { name = hajj_money value = 4000 }
		}

		trigger_event_silently = { id = flavor_son.1001 days = 15 }

	}

	option = {
		name = flavor_son.1000.b

		add_gold = -1000

		custom_tooltip = son_begin_hajj_tt

		hidden_effect = {
			set_variable = { name = hajj_money value = 1000 }
		}

		trigger_event_silently = { id = flavor_son.1001 days = 15 }

	}

	option = {
		name = flavor_son.1000.c

		add_gold = -500

		custom_tooltip = son_begin_hajj_tt

		hidden_effect = {
			set_variable = { name = hajj_money value = 500 }
		}

		trigger_event_silently = { id = flavor_son.1001 days = 15 }
	}

	option = {
		name = flavor_son.1000.d

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }

		custom_tooltip = son_no_hajj_tt
	}
}
```