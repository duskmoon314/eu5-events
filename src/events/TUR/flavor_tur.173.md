## flavor_tur.173 废除德夫希尔梅制度

**时间范围**：1600.1.1 - 1837.1.1，每月 5% 概率触发

**触发条件**：
- 国家已启用政策：德夫希尔梅制度政策 (`devshirme_system_policy`)。
- 国家拥有以下任意一项进步：
  - 奥斯曼包税制 (`ottoman_tax_farming`)
  - 晚期奥斯曼官僚制 (`late_ottoman_bureaucracy`)
- 国内东正教 (`religion:orthodox`) 人口比例超过 5%。

**关键效果**：
- **选项 A (历史选项)**：
  - 永久废除德夫希尔梅制度（设置变量 `devshirme_abolished = 1`）。
  - 移除政策：德夫希尔梅制度政策。
  - 社会价值观变化：
    - 农奴制 vs 自由民：小幅向右移动（趋向自由民）。
    - 贵族政治 vs 财阀政治：小幅向左移动（趋向贵族政治）。
  - 获得少量陆军传统惩罚。
  - 获得少量稳定度加成。
  - 所有东正教人口获得少量满意度加成。
  - 贵族阶层获得大量阶层满意度加成。

- **选项 B**：
  - 获得少量稳定度惩罚。
  - 社会价值观变化：农奴制 vs 自由民小幅向左移动（趋向农奴制）。
  - 贵族阶层获得大量阶层满意度惩罚。

**背景介绍**：
德夫希尔梅制度是奥斯曼帝国时期的一项特殊征兵与官僚选拔制度，主要从帝国境内的基督教家庭（尤其是巴尔干地区）征召男孩，将其培养为帝国的军事精英（耶尼切里近卫军）或行政官员。这一制度在帝国早期为中央集权和军事扩张提供了重要支持。然而，随着时间推移，耶尼切里军团权力膨胀、干涉政治，且帝国境内基督教人口结构变化、民族意识觉醒，该制度的弊端日益显现。进入17世纪后，帝国面临现代化改革压力，废除这一带有强制同化色彩且效率低下的旧制度，成为改革派与保守势力博弈的焦点之一，也关系到帝国内部基督教臣民的忠诚与稳定。

**完整事件代码**：
```pdx
flavor_tur.173 = { #Abolishing Devshirme
	type = country_event
	title = flavor_tur.173.title
	desc = flavor_tur.173.desc

	historical_info = flavor_tur.173.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1600.1.1
		to = 1837.1.1
		monthly_chance = 5
	}

	trigger = {

		has_policy = devshirme_system_policy

		OR = {
			has_advance = ottoman_tax_farming
			has_advance = late_ottoman_bureaucracy
		}

		religion_percentage_in_country = {
    		religion = religion:orthodox
   			value > 0.05
   		}
	}

	immediate = {

		capital = { save_scope_as = target_location }
	}

	option = {
		name = flavor_tur.173.a
		historical_option = yes

		custom_tooltip = devshirme_removed_forever.tt
		set_variable = { name = devshirme_abolished value = 1 }

		remove_policy = policy:devshirme_system_policy

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_right }

		change_societal_value = { type = aristocracy_vs_plutocracy value = societal_value_minor_move_to_left }

		add_army_tradition = army_tradition_mild_penalty

		add_stability = stability_mild_bonus

		custom_tooltip = {
			text = christians_pleased.tt
			every_owned_location = {
				every_pop = {
					limit = {
						owner = root
						religion = religion:orthodox
					}
					add_pop_satisfaction = pop_satisfaction_mild_bonus
				}
			}
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
	}

	option = {
		name = flavor_tur.173.b

		add_stability = stability_mild_penalty

		change_societal_value = { type = serfdom_vs_free_subjects value = societal_value_minor_move_to_left }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
	}
}
```