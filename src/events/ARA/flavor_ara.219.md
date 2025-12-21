## flavor_ara.219 联盟不复存在

**时间范围**
*   事件可触发时间：无明确 `from` 与 `to` 限制。
*   触发概率：无 `monthly_chance` 字段，为条件满足时触发。

**触发条件**
事件仅在满足以下所有条件时触发：
*   当前国家为 **阿拉贡 (ARA)**。
*   国家拥有变量 `union_of_aragon_rebels_variable`。
*   国家拥有变量 `war_of_the_aragonese_union_happened`。
*   国家 **不** 拥有变量 `war_of_the_aragonese_union_is_won`。

**关键效果**
事件触发后，将立即执行以下操作：
*   将角色 `ara_peter_iv_arago` 保存为 `aragon_ruler`。
*   移除变量 `union_of_aragon_rebels_variable`。
*   设置变量 `war_of_the_aragonese_union_is_won` 的值为 `1`。

玩家可从以下选项中选择其一：

*   **选项 A (flavor_ara.219.a)**
    *   **触发条件**：国家同时拥有阶层特权 `estate_privilege:union_privilege` 和 `estate_privilege:general_privilege`。
    *   **效果**：
        *   增加少量正统性 (`legitimacy_weak_bonus`)。
        *   大幅增加稳定度 (`stability_severe_bonus`)。
        *   大幅增加威望 (`prestige_severe_bonus`)。
        *   废除阶层特权 `estate_privilege:general_privilege`。
        *   废除阶层特权 `estate_privilege:union_privilege`。

*   **选项 B (flavor_ara.219.b)**
    *   **触发条件**：国家拥有阶层特权 `estate_privilege:union_privilege`。
    *   **效果**：
        *   增加少量正统性 (`legitimacy_weak_bonus`)。
        *   大幅增加稳定度 (`stability_severe_bonus`)。
        *   大幅增加威望 (`prestige_severe_bonus`)。
        *   废除阶层特权 `estate_privilege:union_privilege`。

*   **选项 C (flavor_ara.219.c)**
    *   **触发条件**：国家拥有阶层特权 `estate_privilege:general_privilege`。
    *   **效果**：
        *   增加少量正统性 (`legitimacy_weak_bonus`)。
        *   大幅增加稳定度 (`stability_severe_bonus`)。
        *   大幅增加威望 (`prestige_severe_bonus`)。
        *   废除阶层特权 `estate_privilege:general_privilege`。

*   **选项 D (flavor_ara.219.d)**
    *   **触发条件**：国家 **不** 拥有变量 `union_privilege_flag`。
    *   **效果**：
        *   增加少量正统性 (`legitimacy_weak_bonus`)。
        *   大幅增加稳定度 (`stability_severe_bonus`)。
        *   极大增加威望 (`prestige_extreme_bonus`)。

**背景介绍**
该事件标志着阿拉贡联合战争（War of the Aragonese Union）的终结。在佩德罗四世统治时期，阿拉贡贵族与城镇为维护其传统特权（“联合特权”）而联合反抗王权，引发了大规模的内战。此事件意味着国王最终战胜了联合起来的反对势力，王权得以巩固，国家得以从分裂和内耗中恢复稳定。不同的选项反映了国王战后处理贵族特权的不同策略。

**完整事件代码**
```plaintext
flavor_ara.219 = { #The Union is no more
	type = country_event
	title = flavor_ara.219.title
	desc = flavor_ara.219.desc
	image = "gfx/interface/illustrations/disaster/peasants_war.dds"
	trigger = {
		tag = ARA
		has_variable = union_of_aragon_rebels_variable
		has_variable = war_of_the_aragonese_union_happened
		not = {has_variable = war_of_the_aragonese_union_is_won}
	}
	immediate = {
		character:ara_peter_iv_arago = {
			save_scope_as = aragon_ruler
		}
		remove_variable = union_of_aragon_rebels_variable
		set_variable = {
			name = war_of_the_aragonese_union_is_won
			value = 1
		}
	}

	option = {
		name = flavor_ara.219.a
		trigger = {
			has_estate_privilege = estate_privilege:union_privilege
			has_estate_privilege = estate_privilege:general_privilege
		}
		add_legitimacy = legitimacy_weak_bonus
		add_stability = stability_severe_bonus
		add_prestige = prestige_severe_bonus

		revoke_estate_privilege = estate_privilege:general_privilege
	 	revoke_estate_privilege = estate_privilege:union_privilege
	}

	option = {
		name = flavor_ara.219.b
		trigger = {
			has_estate_privilege = estate_privilege:union_privilege
		}
		add_legitimacy = legitimacy_weak_bonus
		add_stability = stability_severe_bonus
		add_prestige = prestige_severe_bonus

		revoke_estate_privilege = estate_privilege:union_privilege
	}

	option = {
		name = flavor_ara.219.c
		trigger = {
			has_estate_privilege = estate_privilege:general_privilege
		}
		add_legitimacy = legitimacy_weak_bonus
		add_stability = stability_severe_bonus
		add_prestige = prestige_severe_bonus

		revoke_estate_privilege = estate_privilege:general_privilege
	}

	option = {
		name = flavor_ara.219.d
		trigger = {
			not = {has_variable = union_privilege_flag}
		}
		add_legitimacy = legitimacy_weak_bonus
		add_stability = stability_severe_bonus
		add_prestige = prestige_extreme_bonus
	}
}
```