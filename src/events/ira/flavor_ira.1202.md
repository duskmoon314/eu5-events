## flavor_ira.1202 什叶派移民

**时间范围**  
事件为一次性触发，无具体 `from` 和 `to` 日期限制，触发概率取决于游戏内条件，代码中未指定 `monthly_chance`。

**触发条件**  
- 事件为一次性国家事件（`fire_only_once = yes`）。
- 具体触发条件在代码中未直接给出，需结合游戏内其他机制（如特定日期、国家条件等）判断。

**关键效果**  
- **选项 A（`flavor_ira.1202.a`）**：
  - 社会价值观调整：神秘主义 vs. 法学向“法学”方向微小移动（`change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }`）。
  - 外交影响：所有已知国家中，若其国教为什叶派（`religion = religion:shia`）或拥有什叶派为主导宗教的省份，将对伊拉克（`c:IRA`）添加“恼怒”意见修正（`add_opinion = { target = c:IRA modifier = opinion_irritated }`）。
  - 国家修正：为伊拉克添加“什叶派移民”修正，持续时间为长周期（`add_country_modifier = { modifier = ira_shiite_immigration years = modifier_duration_years_long mode = add_and_extend }`）。

- **选项 B（`flavor_ira.1202.b`）**：
  - 声望提升：获得轻度声望加成（`add_prestige = prestige_mild_bonus`）。
  - 国家修正：为伊拉克添加“自给自足”修正，持续时间为长周期（`add_country_modifier = { modifier = ira_self_sufficiency years = modifier_duration_years_long mode = add_and_extend }`）。

**背景介绍**  
该事件反映了伊拉克在历史上可能面临的宗教人口变动与国内政策选择。选项A涉及接纳什叶派移民，这可能加强国内什叶派社群，但也会引起周边什叶派国家的不满；选项B则侧重于提升国家自给自足能力与声望，可能意味着采取更中立或内向的政策以维持稳定。

**完整事件代码**  
```pdxscript
flavor_ira.1202 = {
	type = country_event
	fire_only_once = yes
	title = flavor_ira.1202.title
	desc = flavor_ira.1202.desc

	option = {
		name = flavor_ira.1202.a
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
		custom_tooltip = {
			text = flavor_ira.1202.a.tt
			every_known_country = {
				limit = {
					OR = {
						religion = religion:shia
						any_owned_location = {
							dominant_religion = religion:shia
						}
					}
				}
				add_opinion = { target = c:IRA modifier = opinion_irritated }
			}
		}
		add_country_modifier = { modifier = ira_shiite_immigration years = modifier_duration_years_long mode = add_and_extend }
	}

	option = {
		name = flavor_ira.1202.b
		add_prestige = prestige_mild_bonus
		add_country_modifier = { modifier = ira_self_sufficiency years = modifier_duration_years_long mode = add_and_extend }
	}
}
```