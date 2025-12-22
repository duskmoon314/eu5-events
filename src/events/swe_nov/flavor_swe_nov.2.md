## flavor_swe_nov.2 劝说诺夫哥罗德改宗

**时间范围**：1337.1.1 - 1400.1.1（每月 5% 概率）

**触发条件**：
*   国家 `NOV`（诺夫哥罗德）必须存在。
*   诺夫哥罗德的宗教与瑞典（事件触发国）的宗教不同。
*   诺夫哥罗德的宗教与瑞典的宗教属于同一宗教组。
*   瑞典的宗教组必须是基督教组。

**关键效果**：
*   **选项 A (历史选项)**
    *   名称：`flavor_swe_nov.2.a`
    *   效果：
        *   增加 `clergy_estate`（神职人员阶层）的阶层满意度（`estate_satisfaction_mild_bonus`）。
        *   对诺夫哥罗德（`scope:novgorod_country`）在7天后静默触发事件 `flavor_swe_nov.3`。
        *   将瑞典神学家（`scope:swedish_theologian`）移动至诺夫哥罗德。
*   **选项 B**
    *   名称：`flavor_swe_nov.2.b`
    *   效果：
        *   改变社会价值观，使 `spiritualist_vs_humanist`（灵性主义 vs 人文主义）向灵性主义方向移动（`societal_value_move_to_left`）。
        *   减少 `clergy_estate`（神职人员阶层）的阶层满意度（`estate_satisfaction_mild_penalty`）。
        *   AI选择此选项的基础权重因子为1。

**背景介绍**：
在14世纪，瑞典作为北欧的天主教国家，与信奉东正教的邻居诺夫哥罗德共和国之间存在着宗教差异。此事件模拟了瑞典试图通过派遣神学家，劝说同属基督教但教派不同的诺夫哥罗德改信天主教的外交与宗教努力。这一过程反映了中世纪后期基督教世界内部，天主教与东正教之间为扩大影响力而进行的互动与博弈。

**完整事件代码**：
```event
flavor_swe_nov.2 = {
	type = country_event
	fire_only_once = yes
	title = flavor_swe_nov.2.title
	desc = flavor_swe_nov.2.desc
	dynamic_historical_event = {
		tag = SWE
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 5
	}
	trigger = {
		country_exists = c:NOV
		c:NOV = {
			NOT = { religion = root.religion }
			religion.group = root.religion.group
		}
		religion.group = religion_group:christian
	}
	illustration_tags = {
        10 = regular
        10 = interior
    }
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		c:NOV = {
			save_scope_as = novgorod_country
		}
		save_scope_as = sweden_country
		create_theologian_with_semi_random_stats = yes
	}
	#Persuade Novgorod to convert to Catholicism
	option = {
		name = flavor_swe_nov.2.a
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		custom_tooltip = {
			text = flavor_swe_nov.2.a.tt
			scope:novgorod_country = {
				trigger_event_silently = {
					id = flavor_swe_nov.3
					days = 7
				}
			}
			scope:swedish_theologian = {
				move_country = scope:novgorod_country
			}
		}
	}
	#They are just filthy heretics
	option = {
		name = flavor_swe_nov.2.b
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_move_to_left }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
		ai_chance = {
			factor = 1
		}
	}
}
```