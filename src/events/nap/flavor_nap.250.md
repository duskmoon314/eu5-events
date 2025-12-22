## flavor_nap.250 女王审判

**时间范围**：1348年2月1日 - 1360年1月1日（每月 20% 概率触发）

**触发条件**：
- 教皇国（`c:PAP`）存在。
- 角色 `nap_giovanna_i_anjou`（那不勒斯的乔瓦娜一世·安茹）存在。
- 当前统治者是角色 `nap_giovanna_i_anjou`。
- 国家拥有变量 `andras_was_killed_flag`。

**关键效果**：
- **选项 A (历史选项)**：
  - 贵族阶层满意度：轻微惩罚。
  - 神职人员阶层满意度：微弱增益。
  - 市民阶层满意度：轻微惩罚。
  - 农民阶层满意度：轻微惩罚。
  - 正统性：大幅增益。
  - 威望：极大惩罚。
  - 匈牙利（`c:HUN`）对本国看法：`opinion_backward_monarch`（负面）。
  - 教皇国（`c:PAP`）对本国看法：`opinion_supportive_monarch`（正面）。
  - 若当前时代**不是**“传统时代”或“文艺复兴时代”，则社会价值观“外向 vs 内向”向左移动。
- **选项 B**：
  - 若当前时代**不是**“传统时代”或“文艺复兴时代”，则社会价值观“外向 vs 内向”向右移动。
  - 正统性：轻微惩罚。
  - 威望：微弱惩罚。
  - 神职人员阶层满意度：严重惩罚。
  - 贵族阶层满意度：微弱增益。
  - 市民阶层满意度：微弱增益。
  - 农民阶层满意度：微弱增益。
  - 匈牙利（`c:HUN`）获得对那不勒斯（`c:NAP`）的“宣称王位”宣战理由，并对本国看法：`opinion_backward_monarch`（负面）。
  - 教皇国（`c:PAP`）对本国看法：`opinion_backward_monarch`（负面）。
- **选项 C**：
  - 神职人员阶层满意度：轻微增益。
  - 匈牙利（`c:HUN`）对本国看法：`opinion_backward_monarch`（负面）。
  - 教皇国（`c:PAP`）对本国看法：`opinion_supportive_monarch`（正面）。
  - 当前统治者（乔瓦娜一世）加入神职人员阶层，并退位。
  - 若本国是某个国际组织的宗主国，则该组织的每个成员将在20天后静默触发事件 `flavor_nap.301`。

**背景介绍**：
该事件反映了1348年后，那不勒斯女王乔瓦娜一世因其第一任丈夫匈牙利王子安德拉斯的死亡而面临的审判危机。安德拉斯之死引发了广泛怀疑，乔瓦娜一世被指控参与谋杀。事件的核心在于她如何应对来自匈牙利王室、国内各阶层以及教廷的压力。不同的选择将决定她的统治合法性、国内外关系以及个人命运，深刻影响那不勒斯王国的稳定与未来走向。

**完整事件代码**：
```pdx
flavor_nap.250 = { #The Trial of the Queen
	hide_portraits = yes
	type = country_event

	title = flavor_nap.250.title
	desc = flavor_nap.250.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		from = 1348.2.1
		to = 1360.1.1
		monthly_chance = 20
	}

	trigger = {
		country_exists = c:PAP
		exists = character:nap_giovanna_i_anjou
		ruler ?= character:nap_giovanna_i_anjou
		has_variable = andras_was_killed_flag
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:hun_andras = {
			save_scope_as = prince_consort
		}
		character:nap_giovanna_i_anjou = {
			save_scope_as = target_character
		}
		location:avignon = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_nap.250.a
		custom_tooltip = flavor_nap.250.a.tt
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_mild_penalty }
		add_legitimacy = legitimacy_severe_bonus
		add_prestige = prestige_extreme_penalty

		c:HUN = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
		c:PAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}
		if = {
			limit = {
				NOR = {
					current_age = age_1_traditions
					current_age = age_2_renaissance
				}
			}
			change_societal_value = { type = outward_vs_inward value = societal_value_move_to_left }
		}
	}
	option = {
		name = flavor_nap.250.b
		if = {
			limit = {
				NOR = {
					current_age = age_1_traditions
					current_age = age_2_renaissance
				}
			}
			change_societal_value = { type = outward_vs_inward value = societal_value_move_to_right }
		}
		add_legitimacy = legitimacy_mild_penalty
		add_prestige = prestige_weak_penalty
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_penalty }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_weak_bonus }
		c:HUN = {
			add_casus_belli = { target = c:NAP type = casus_belli:cb_claim_throne}
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
		c:PAP = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
	}
	option = {
		name = flavor_nap.250.c
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		c:HUN = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
		c:PAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}

		ruler = {
			change_character_estate = estate_type:clergy_estate
			remove_ruler = root
		}
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301  days = 20 }
			}
		}
	}
}
```