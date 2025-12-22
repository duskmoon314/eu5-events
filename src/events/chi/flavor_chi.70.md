## [flavor_chi.70] 宦官专权危机

**时间范围**：无明确起止日期（动态事件），触发后每月概率取决于 `monthly_chance` 未在代码中指定，通常为默认值。

**触发条件**：
- 国家拥有宦官（`has_eunuchs = yes`）
- 宦官势力修正值大于等于3（`modifier:eunuch_power >= 3`）
- 国家拥有“强大的宦官”修正（`has_country_modifier = chi_powerful_eunuch`）
- 国家至少拥有1名角色（`num_characters >= 1`）

**关键效果**：
- **选项A（flavor_chi.70.a）**：
  - 严重损失威望（`add_prestige = prestige_severe_penalty`）
  - 刺杀一名非统治者、非宦官的随机角色（`kill_character`，理由为刺杀）
- **选项B（flavor_chi.70.b）**：
  - 极端损失稳定度（`add_stability = stability_extreme_penalty`）
  - 移除“强大的宦官”国家修正（`remove_country_modifier = chi_powerful_eunuch`）
  - 若存在“宦官政府”修正，则一并移除
  - 将事件中的宦官角色监禁10年（`imprison_character_effect`）

**背景介绍**：
在明朝等拥有宦官制度的王朝中，当宦官势力过度膨胀、权倾朝野时，常会引发严重的政治危机。宦官可能结党营私、排除异己，甚至威胁皇权与朝政稳定。此事件模拟了当宦官权力达到顶峰时，统治者面临的艰难抉择：是默许其清除政敌，还是果断镇压宦官势力以恢复朝纲，但需承受政局动荡的代价。

**完整事件代码**：
```pdx
flavor_chi.70 = {
	type = country_event
	title = flavor_chi.70.title
	desc = flavor_chi.70.desc

	illustration_tags = {
		10 = interior
		10 = angry
	}

	trigger = {
		has_eunuchs = yes
		modifier:eunuch_power >= 3
		has_country_modifier = chi_powerful_eunuch
		num_characters >= 1
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_or_target_eunuch_character = yes
		random_character = {
			limit = {
				NOT = { is_ruler = yes }
				NOT = { this = scope:eunuch }
			}
			save_scope_as = murder_target
		}
	}

	option = {
		name = flavor_chi.70.a

		add_prestige = prestige_severe_penalty
		kill_character = {
			target = scope:murder_target
			reason = assassination
		}
	}
	option = {
		name = flavor_chi.70.b

		add_stability = stability_extreme_penalty
		remove_country_modifier = chi_powerful_eunuch
		if = {
			limit = {
				has_country_modifier = chi_eunuch_government
			}
			remove_country_modifier = chi_eunuch_government
		}

		scope:eunuch = {
			imprison_character_effect = {
				years = 10
			}
		}
	}
}
```