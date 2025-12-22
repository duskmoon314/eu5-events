## [flavor_nap.270] 虔诚的萨布朗的埃尔泽亚尔

**时间范围**：1371.1.1 - 1401.1.1（每月 3% 概率）

**触发条件**：
- 国家为 `NAP` 或 `TWS`。
- 宗教影响力 (`religious_influence`) 大于等于 50。
- 国教为天主教 (`religion:catholic`)。

**关键效果**：
- **选项 A (历史选项)**：
  - 将角色 `nap_elzear_sabran` 册封为 `NAP` 的圣人 (`make_saint`)。
  - 获得大量威望 (`add_prestige = prestige_severe_bonus`)。
  - 大幅提升神职人员阶层满意度 (`add_estate_satisfaction = estate_satisfaction_severe_bonus`)。
  - 大幅降低宗教影响力 (`add_religious_influence = religious_influence_ultimate_penalty`)。
- **选项 B**：
  - 轻微降低神职人员阶层满意度 (`add_estate_satisfaction = estate_satisfaction_mild_penalty`)。

**背景介绍**：
该事件围绕14世纪那不勒斯王国（NAP）的埃尔泽亚尔·德·萨布朗展开。埃尔泽亚尔是一位以虔诚和苦修闻名的贵族，后来被天主教会封为圣人。事件反映了在宗教影响力高涨的天主教王国中，统治者面临是否正式承认并推崇这位本地圣徒的抉择。选择册封圣人可以极大地巩固与教会的关系并提升王室威望，但可能会消耗部分宗教影响力；而拒绝则可能引起神职人员的不满。

**完整事件代码**：
```pdx
flavor_nap.270 = { #The pious Elzéar of Sabran
	type = country_event

	title = flavor_nap.270.title
	desc = flavor_nap.270.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		tag = TWS
		from = 1371.1.1
		to = 1401.1.1
		monthly_chance = 3
	}

	trigger = {
		religious_influence >= 50
		religion = religion:catholic
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		character:nap_carlo_anjou = {
			save_scope_as = carlo_anjou
		}
		character:nap_elzear_sabran = {
			save_scope_as = elzear_sabran
		}

	}

	option = {
		name = flavor_nap.270.a
		historical_option = yes
		trigger = {
			religious_influence >= 50
		}
		scope:elzear_sabran = {
			make_saint = c:NAP
		}
		add_prestige = prestige_severe_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_bonus }
		add_religious_influence = religious_influence_ultimate_penalty

	}
	option = {
		name = flavor_nap.270.b

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
	}
}
```