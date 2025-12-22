## flavor_nap.280 两西西里统一

**时间范围**：无特定时间范围（`from` 和 `to` 未定义），事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**：
- 国家标签为 **TWS**（两西西里王国）。

**关键效果**：
- **选项 A**：
  - **名称**：`flavor_nap.280.a`
  - **触发条件**：当前首都 **不是** 巴勒莫（`location:palermo`），且国家 **拥有** 巴勒莫地区。
  - **效果**：
    - 将首都迁至巴勒莫（`set_capital = location:palermo`）。
    - 所有阶层（贵族、教士、市民、农民）满意度小幅增加（`estate_satisfaction_weak_bonus`）。
    - 正统性大幅增加（`legitimacy_severe_bonus`）。
    - 威望极大增加（`prestige_extreme_bonus`）。
- **选项 B**：
  - **名称**：`flavor_nap.280.b`
  - **触发条件**：当前首都 **不是** 那不勒斯（`location:naples`），且国家 **拥有** 那不勒斯地区。
  - **效果**：
    - 将首都迁至那不勒斯（`set_capital = location:naples`）。
    - 所有阶层（贵族、教士、市民、农民）满意度小幅增加（`estate_satisfaction_weak_bonus`）。
    - 正统性大幅增加（`legitimacy_severe_bonus`）。
    - 威望极大增加（`prestige_extreme_bonus`）。
- **选项 C**：
  - **名称**：`flavor_nap.280.c`
  - **触发条件**：无（默认选项）。
  - **效果**：
    - 所有阶层（贵族、教士、市民、农民）满意度小幅增加（`estate_satisfaction_weak_bonus`）。
    - 正统性大幅增加（`legitimacy_severe_bonus`）。
    - 威望极大增加（`prestige_extreme_bonus`）。

**背景介绍**：
该事件模拟了两西西里王国统一后，关于新首都选址的政治决策。历史上，两西西里王国由那不勒斯王国和西西里王国合并而成，首都的选择（那不勒斯或巴勒莫）象征着对半岛或岛屿统治重心的倾斜，影响着国内各阶层的支持与国家的威望。

**完整事件代码**：
```plaintext
flavor_nap.280 = { #The Two Sicilies Reunited
	type = country_event

	title = flavor_nap.280.title
	desc = flavor_nap.280.desc


	fire_only_once = yes

	trigger = {
		tag = TWS
	}

	immediate = {
	}

	option = {
		name = flavor_nap.280.a
		trigger = {
			NOT = { capital = location:palermo }
			any_owned_location = { this = location:palermo }
		}
		set_capital = location:palermo
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_weak_bonus }
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_extreme_bonus

	}

	option = {
		name = flavor_nap.280.b
		trigger = {
			NOT = { capital = location:naples }
			any_owned_location = { this = location:naples }
		}
		set_capital = location:naples
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_weak_bonus }
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_extreme_bonus
	}

	option = {
		name = flavor_nap.280.c
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_weak_bonus }
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_extreme_bonus
	}
}
```