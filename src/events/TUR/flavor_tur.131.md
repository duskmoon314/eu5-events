## flavor_tur.131 狼群中的绵羊

**时间范围**：1600.1.1 - 1737.1.1（每月 5% 概率）

**触发条件**：
- 国家已拥有 `a_reformation_janissaries_advance` 这项进步。
- 任意拥有的省份满足以下所有条件：
  - 拥有建筑 `janissary_barracks`（耶尼切里兵营）。
  - 存在任意人口满足：
    - 宗教属于 `religion_group:muslim`（穆斯林宗教组）。
    - 人口类型为 `pop_type:nobles`（贵族）。

**关键效果**：
- **选项 A (历史选项)**：
  - 社会价值观变化：
    - `capital_economy_vs_traditional_economy`（资本经济 vs 传统经济）：大幅向左移动。
    - `serfdom_vs_free_subjects`（农奴制 vs 自由民）：轻微向右移动。
  - 经济效果：
    - 国库收入：获得相当于2倍规模的金币。
    - 通货膨胀：增加 `inflation_weak_bonus`。
  - 军事效果：
    - 陆军传统：增加 `army_tradition_mild_penalty`。
  - 人口操作：
    - 在事件指定的 `janissary_location`（拥有耶尼切里兵营且存在穆斯林贵族人口的人口最多省份）中，随机选取一个符合条件的穆斯林贵族人口，将其中的50%分裂为 `pop_type:burghers`（市民）人口。
- **选项 B**：
  - 军事效果：
    - 陆军传统：增加 `army_tradition_mild_bonus`。
  - 阶层效果：
    - `estate_type:burghers_estate`（市民阶层）满意度：增加 `estate_satisfaction_mild_penalty`。
  - 社会价值观变化：
    - `serfdom_vs_free_subjects`（农奴制 vs 自由民）：轻微向左移动。

**背景介绍**：
此事件反映了奥斯曼帝国历史上耶尼切里军团（Janissaries）与帝国传统社会结构之间日益紧张的矛盾。随着耶尼切里从精锐的军事力量逐渐演变为一个拥有特权和强大政治影响力的世袭集团，他们开始与原有的穆斯林贵族阶层产生利益冲突，并涉足经济领域，对帝国的财政、社会结构和军事传统构成了复杂的影响。事件展现了帝国中央在面对这一“国中之国”的军事特权阶层时，可能采取的不同应对策略及其带来的深远后果。

**完整事件代码**：
```pdx
flavor_tur.131 = { #Sheeps among the Wolves
	type = country_event
	title = flavor_tur.131.title
	desc = flavor_tur.131.desc

	historical_info = flavor_tur.131.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1600.1.1
		to = 1737.1.1
		monthly_chance = 5
	}

	trigger = {

		has_advance = a_reformation_janissaries_advance

		any_owned_location = {
			has_building = building_type:janissary_barracks
			any_pop = {
				religion.group = religion_group:muslim
				pop_type = pop_type:nobles
			}
		}
	}

	immediate = {

		ordered_owned_location = {
			order_by = population
			limit = {
				has_building = building_type:janissary_barracks
				any_pop = {
					religion.group = religion_group:muslim
					pop_type = pop_type:nobles
				}
			}
			max = 1
			save_scope_as = janissary_location
		}
	}

	option = {
		name = flavor_tur.131.a
		historical_option = yes

		change_societal_value = { type = capital_economy_vs_traditional_economy value = societal_value_large_move_to_left }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }


		change_gold_effect = { scale = 2 }

		add_inflation = inflation_weak_bonus

		add_army_tradition = army_tradition_mild_penalty

		scope:janissary_location = {
			random_pop = {
				limit = {
					religion.group = religion_group:muslim
					pop_type = pop_type:nobles
				}
				split_pop = {
					fraction = 0.5
					type = pop_type:burghers
				}
			}
		}
	}

	option = {
		name = flavor_tur.131.b

		add_army_tradition = army_tradition_mild_bonus

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_left }
	}
}
```