## flavor_pap.1500 圣彼得大教堂的建造

**时间范围**：1500.1.1 - 1550.1.1（每月 5% 概率触发）

**触发条件**：
*   事件仅对标签为 `PAP`（教宗国）的国家触发。
*   事件在游戏时间中仅会触发一次。

**关键效果**：
事件提供了五个选项，根据艺术家米开朗基罗是否存活并受雇于教宗国，部分选项的可用性会发生变化。

*   **选项 A：用教皇的钱建造大教堂**
    *   **触发条件**：艺术家米开朗基罗不存在或未受雇于教宗国。
    *   **效果**：
        *   减少国库资金（`change_gold_effect = { scale = -2 }`）。
        *   为国家添加持续120年的修正 `saint_peter_basilica_being_built_with_own_money`。
        *   在120年后静默触发后续事件 `flavor_pap.1501`。

*   **选项 B：用赎罪券的钱建造它**
    *   **触发条件**：艺术家米开朗基罗不存在或未受雇于教宗国。
    *   **效果**：
        *   为天主教信仰添加持续120年的宗教修正 `saint_peter_basilica_being_built_with_indulgences`。
        *   为国家添加持续120年的修正 `saint_peter_basilica_being_built`。
        *   在120年后静默触发后续事件 `flavor_pap.1501`。

*   **选项 C：用教皇的钱和米开朗基罗建造大教堂**
    *   **触发条件**：艺术家米开朗基罗存在并受雇于教宗国。
    *   **效果**：
        *   减少国库资金（`change_gold_effect = { scale = -2 }`）。
        *   设置变量 `michaelangelo_embellished_st_peters = yes`。
        *   为国家添加持续120年的修正 `saint_peter_basilica_being_built_with_own_money`。
        *   在120年后静默触发后续事件 `flavor_pap.1501`。

*   **选项 D：用赎罪券的钱和米开朗基罗建造它**（**历史选项**）
    *   **触发条件**：艺术家米开朗基罗存在并受雇于教宗国。
    *   **效果**：
        *   设置变量 `michaelangelo_embellished_st_peters = yes`。
        *   为天主教信仰添加持续120年的宗教修正 `saint_peter_basilica_being_built_with_indulgences`。
        *   为国家添加持续120年的修正 `saint_peter_basilica_being_built`。
        *   在120年后静默触发后续事件 `flavor_pap.1501`。

*   **选项 E：不建造它**
    *   **效果**：
        *   增加少量政府权力（`add_government_power = government_power_mild_bonus`）。
        *   增加少量威望（`add_prestige = prestige_weak_bonus`）。

**背景介绍**：
16世纪初，教宗国面临一项重大决定：是否要重建位于罗马的圣彼得大教堂。这项宏伟的工程耗资巨大，资金来源成为关键问题。是动用教廷自身的财富，还是通过出售赎罪券来筹集资金？与此同时，如果当时最杰出的艺术家米开朗基罗·博纳罗蒂正为教廷服务，他的参与将可能使这座建筑成为不朽的艺术杰作。这一决策不仅关乎建筑本身，也深刻影响着教廷的财政、天主教世界的宗教情绪以及文艺复兴艺术的巅峰成就。

**完整事件代码**：
```pdx
flavor_pap.1500 = {
	type = country_event
	title = flavor_pap.1500.title
	desc = flavor_pap.1500.desc
	historical_info = flavor_pap.1500.historical_info
	fire_only_once = yes
	dynamic_historical_event = {
		tag = PAP
		from = 1500.1.1
		to = 1550.1.1
		monthly_chance = 5
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		if = {
			limit = {
				character:michelangelo_artist = {
					is_alive = yes
					owner = root
				}
			}
			character:michelangelo_artist ?= {
				save_scope_as = michaelangelo_scope
			}
		}
	}

	option = {#Build the Basilica with the Pope's money
		name = flavor_pap.1500.a
		trigger = {
			not = {
				exists = scope:michaelangelo_scope
			}
		}

		change_gold_effect = { scale = -2 }

		add_country_modifier = {
			modifier = saint_peter_basilica_being_built_with_own_money
			years = 120
			mode = add
		}
		trigger_event_silently = { id = flavor_pap.1501  years = 120 }
	}

	option = {#Build it using indulgences money
		name = flavor_pap.1500.b
		trigger = {
			not = {
				exists = scope:michaelangelo_scope
			}
		}

		religion:catholic = {
			add_religion_modifier = {
				modifier = saint_peter_basilica_being_built_with_indulgences
				years = 120
				mode = add
			}
		}
		add_country_modifier = {
			modifier = saint_peter_basilica_being_built
			years = 120
			mode = add
		}
		trigger_event_silently = { id = flavor_pap.1501  years = 120 }
	}

	option = {#Build the Basilica with the Pope's money and Michaelangelo
		name = flavor_pap.1500.c
		trigger = {
			exists = scope:michaelangelo_scope
		}
		change_gold_effect = { scale = -2 }
		set_variable = { name = michaelangelo_embellished_st_peters value = yes }
		add_country_modifier = {
			modifier = saint_peter_basilica_being_built_with_own_money
			years = 120
			mode = add
		}
		trigger_event_silently = { id = flavor_pap.1501  years = 120 }
	}

	option = {#Build it using indulgences money and Michaelangelo
		name = flavor_pap.1500.d
		historical_option = yes
		trigger = {
			exists = scope:michaelangelo_scope
		}
		set_variable = { name = michaelangelo_embellished_st_peters value = yes }
		religion:catholic = {
			add_religion_modifier = {
				modifier = saint_peter_basilica_being_built_with_indulgences
				years = 120
				mode = add
			}
		}
		add_country_modifier = {
			modifier = saint_peter_basilica_being_built
			years = 120
			mode = add
		}
		trigger_event_silently = { id = flavor_pap.1501  years = 120 }
	}

	option = {#Don't build it
		name = flavor_pap.1500.e
		add_government_power = government_power_mild_bonus
		add_prestige = prestige_weak_bonus
	}
}
```