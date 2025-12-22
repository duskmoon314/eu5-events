## flavor_tur.68 伊斯兰教长

**时间范围**：1460.1.1 - 1537.1.1 （每月 10% 概率）

**触发条件**：
- 国家宗教属于穆斯林宗教组。
- 国家拥有变量 `sheikh_ul_islam`。
- 国内存在至少一个**没有** `sheikh_ul_islam_modifier` 人物修正的任意角色。

**关键效果**：
- **选项 A (历史选项)**：
  - 将创建的角色（伊斯兰教长）移动到本国。
  - 为该角色添加 `sheikh_ul_islam_modifier` 修正，持续时间为无限（`years = -1` 且 `mode = add_and_extend`）。
  - 教士阶层满意度 **-10%**。
  - 农民阶层满意度 **+20%**。
- **选项 B**：
  - 静默处决创建的角色（伊斯兰教长）。
  - 社会价值观向“神秘主义 vs 法学”的**右侧**（法学方向）移动。

**背景介绍**：
此事件模拟了奥斯曼帝国（TUR）在15世纪末至16世纪初设立“伊斯兰教长”（Shaykh al-Islām）这一重要宗教官职的历史进程。伊斯兰教长是帝国最高的宗教权威，负责解释伊斯兰教法、管理宗教事务并对苏丹的重大决策提供宗教合法性意见。他的任命与权力平衡深刻影响着帝国社会结构、各阶层（尤其是教士与农民）的满意度以及国家在宗教神秘主义与法学传统之间的价值取向。

**完整事件代码**：
```pdx
flavor_tur.68 = { #Shaykh al-Islām #2
	type = country_event
	title = flavor_tur.68.title
	desc = flavor_tur.68.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1460.1.1
		to = 1537.1.1
		monthly_chance = 10
	}

	historical_info = flavor_tur.68.historical_info


	trigger = {

		religion.group = religion_group:muslim

		has_variable = sheikh_ul_islam

		any_character = {
			NOT = { has_character_modifier = sheikh_ul_islam_modifier }
		}
	}

	immediate = {
		create_character = {
			estate = estate_type:clergy_estate
			culture = root.culture
			religion = root.religion
			save_scope_as = target_character
			create_in_limbo = yes
		}

		scope:target_character = {
			set_to_limited_random_stats = {
				max_adm = 90
				min_adm = 60
				max_dip = 90
				min_dip = 60
				max_mil = 50
				min_mil = 20
			}
		}
	}

	option = {
		name = flavor_tur.68.a
		historical_option = yes

		scope:target_character = {
			move_country = root
			add_character_modifier = {
				modifier = sheikh_ul_islam_modifier
				years = -1
				mode = add_and_extend
			}
		}

		add_estate_satisfaction = { type = estate_type:clergy_estate value = -0.10 }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = 0.20 }
	}

	option = {
		name = flavor_tur.68.b

   		kill_character_silently = scope:target_character
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
	}
}
```