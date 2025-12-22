## [flavor_jap.103] 足利尊氏对高师直的刺杀企图

**时间范围**：1348.8.1 - 1360.1.1（每月 25% 概率）

**触发条件**：
- 国家拥有统治者。
- 人物 `jap_kou_no_moronao`（高师直）存活。
- 人物 `jap_ashikaga_tadayoshi`（足利尊氏）存活。
- 国家拥有变量 `jap_tadayoshi_may_rebel`。

**关键效果**：
- **选项 A：将尊氏逐出行政机构！**
  - **历史选项**：是
  - 效果：
    - 稳定性：`stability_severe_penalty`（严重惩罚）
    - 设置变量 `tadayoshi_to_south_court`，持续12年
    - 对人物 `ask_tadayoshi`（足利尊氏）添加角色修正 `jap_tadayoshi_remove_from_court`，持续1年
- **选项 B：饶恕尊氏**
  - 效果：
    - 威望：`prestige_mild_penalty`（轻度惩罚）
    - 荣誉：`honor_weak_penalty`（微弱惩罚）
    - 稳定性：`stability_weak_penalty`（微弱惩罚）
- **选项 C：罢免师直，任命尊氏**
  - 效果：
    - 稳定性：`stability_extreme_penalty`（极端惩罚）
    - 荣誉：`honor_mild_penalty`（轻度惩罚）
    - 移除国家修正 `jap_moronao_shitsuji`
    - 移除人物 `kou_no_moronao`（高师直）的角色修正 `jap_shitsuji_deputy`
    - 对人物 `ask_tadayoshi`（足利尊氏）添加角色修正 `jap_shitsuji_deputy`，持续1年

**背景介绍**：
此事件模拟了日本南北朝时期，室町幕府内部的一次重大政治危机。足利尊氏（尊氏）作为幕府的重要人物，对当时掌握实权的执事高师直（师直）的统治感到不满，策划了刺杀行动。事件反映了幕府早期权力核心的激烈斗争，以及尊氏与师直之间紧张的派系关系，其结局将直接影响幕府的稳定和权力结构。

**完整事件代码**：
```pdx
flavor_jap.103 = { # Attempted Assination of Moronao by Tadayoshi
	hide_portraits = yes
	type = country_event
	title = flavor_jap.103.title
	desc = flavor_jap.103.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1348.8.1
		to = 1360.1.1
		monthly_chance = 25
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	trigger = {
		has_ruler = yes
		character:jap_kou_no_moronao ?= {
			is_alive = yes
		}
		character:jap_ashikaga_tadayoshi ?= {
			is_alive = yes
		}
		has_variable = jap_tadayoshi_may_rebel
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
		character:jap_kou_no_moronao ?= { save_scope_as = kou_no_moronao }
		character:jap_ashikaga_tadayoshi ?= { save_scope_as = ask_tadayoshi }
	}

	option = { # Expel Tadayoshi from the administration!
		name = flavor_jap.103.a
		historical_option = yes
		add_stability = stability_severe_penalty
		set_variable = { name = tadayoshi_to_south_court years = 12 }
		scope:ask_tadayoshi = {
			add_character_modifier = {
				modifier = jap_tadayoshi_remove_from_court
				years = -1
				mode = add
			}
		}
	}
	option = { # Spare Tadayoshi
		name = flavor_jap.103.b
		add_prestige = prestige_mild_penalty
		add_honor = honor_weak_penalty
		add_stability = stability_weak_penalty
	}

	option = { # Remove Moronao and appoint Tadayoshi
		name = flavor_jap.103.c
		add_stability = stability_extreme_penalty
		add_honor = honor_mild_penalty
		remove_country_modifier = jap_moronao_shitsuji
		scope:kou_no_moronao = {
			remove_character_modifier = jap_shitsuji_deputy
		}
		scope:ask_tadayoshi = {
			add_character_modifier = {
				modifier = jap_shitsuji_deputy
				years = -1
				mode = add
			}
		}
	}

	after = {
		remove_variable = jap_tadayoshi_may_rebel
	}
}
```