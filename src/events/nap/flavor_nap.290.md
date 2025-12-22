## flavor_nap.290 怨恨的王夫

**时间范围**：1342.1.1 - 1399.12.31（每月概率未指定）

**触发条件**：
- 当前年份在1342年至1399年之间。
- 国家拥有变量 `prince_consort_enraged_flag`。
- 满足以下任一情况：
  1. 当前统治者为 `character:nap_giovanna_i_anjou`，且她与 `character:hun_andras` 均存活，同时 `hun_andras` 的第一配偶是 `nap_giovanna_i_anjou`。
  2. 当前统治者为 `character:nap_maria_anjou_ii`，且她与 `character:hun_andras` 均存活，同时 `hun_andras` 的第一配偶是 `nap_maria_anjou_ii`。

**关键效果**：
- **选项 A (flavor_nap.290.a) - 历史选项**：
  - 刺杀 `character:hun_andras`，凶手为当前统治者。
  - 移除变量 `prince_consort_enraged_flag`。
  - 设置变量 `andras_was_killed_flag` 为 1。
  - 为贵族阶层增加大量满意度。
  - 匈牙利获得对那不勒斯的“宣称王位”宣战理由，并因“落后君主”对那不勒斯产生负面看法。
- **选项 B (flavor_nap.290.b)**：
  - 将 `character:hun_andras` 设为新统治者。
  - 若国家属于某个国际组织，则每个成员将在20天后静默触发事件 `flavor_nap.301`。
  - 移除变量 `prince_consort_enraged_flag`。
  - 为贵族阶层增加少量满意度惩罚。
- **选项 C (flavor_nap.290.c)**：
  - 为国家添加持续2年的“丧失法律行为能力”修正。
  - 为贵族阶层增加少量满意度惩罚。

**背景介绍**：
该事件反映了14世纪中后期那不勒斯王国宫廷内部因王夫（匈牙利王子安德拉斯）与女王（乔万娜一世或玛丽亚二世）关系紧张而引发的政治危机。王夫因权力受限或感情疏远而产生怨恨，迫使统治者面临抉择：是采取极端手段清除威胁，还是让位妥协，抑或通过法律手段暂时规避责任，每种选择都将深刻影响贵族支持度与对外关系。

**完整事件代码**：
```pdx
flavor_nap.290 = { #The Resentful Prince Consort
	type = country_event

	title = flavor_nap.290.title
	desc = flavor_nap.290.desc

	trigger = {
		current_year >= 1342
		current_year < 1400
		has_variable = prince_consort_enraged_flag
		OR = {
			and = {
				ruler = character:nap_giovanna_i_anjou
				character:nap_giovanna_i_anjou = {
					is_alive = yes
				}
				character:hun_andras = {
					is_alive = yes
					first_spouse = character:nap_giovanna_i_anjou
				}
			}
			and = {
				ruler = character:nap_maria_anjou_ii
				character:nap_maria_anjou_ii = {
					is_alive = yes
				}
				character:hun_andras = {
					is_alive = yes
					OR = {
						first_spouse = character:nap_maria_anjou_ii
					}
				}
			}
		}
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:hun_andras = {
			save_scope_as = prince_consort
		}
	}

	option = {
		name = flavor_nap.290.a
		historical_option = yes
		kill_character = {
			target = character:hun_andras
			reason = assassination
			killer = ruler
		}
		remove_variable = prince_consort_enraged_flag
		set_variable = { name = andras_was_killed_flag value = 1 }
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }
		c:HUN = {
			add_casus_belli = {
				target = c:NAP
				type = casus_belli:cb_claim_throne
				character = scope:prince_consort
			}
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
	}
	option = {
		name = flavor_nap.290.b
		set_new_ruler = character:hun_andras
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.301  days = 20 }
			}
		}
		remove_variable = prince_consort_enraged_flag
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
	option = {
		name = flavor_nap.290.c
		add_country_modifier = { modifier = loss_of_legal_competence years = 2 mode = add_and_extend }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
}
```