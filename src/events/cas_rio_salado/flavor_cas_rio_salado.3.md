## flavor_cas_rio_salado.3 格拉纳达的回应

**时间范围**：无明确起止日期（`from`/`to` 未定义），事件仅能触发一次（`fire_only_once = yes`）。

**触发条件**：此事件为动态历史事件，其触发依赖于其他前置事件（如 `flavor_cas_rio_salado` 系列事件）的调用，代码中未定义独立的 `trigger` 字段。

**关键效果**：
- **选项 A (flavor_cas_rio_salado_response.34.a)**：
  - 如果当前国家 **未与** 摩洛哥（`c:MOR`）结盟，则 **与摩洛哥建立同盟关系**。
  - 如果当前国家 **已与** 摩洛哥结盟，则 **摩洛哥对本国增加“外交行动”好感度修正**（`opinion_diplomatic_move`）。
- **选项 B (flavor_cas_rio_salado_response.34.b)**：
  - **历史选项**（根据上下文推断，通常此类惩罚性选项为历史走向）。
  - 国家获得 **巨额威望惩罚**（`prestige_extreme_penalty`）。
  - 国家获得 **巨额正统性惩罚**（`legitimacy_extreme_penalty`）。

**背景介绍**：
此事件模拟了14世纪中叶，伊比利亚半岛上基督教王国卡斯蒂利亚与穆斯林政权格拉纳达及北非马林王朝之间的复杂互动。在萨拉多河战役（1340年）前后，格拉纳达埃米尔国面临关键抉择：是加强与北非穆斯林盟友摩洛哥的军事同盟以对抗卡斯蒂利亚的扩张，还是因未能有效响应盟友号召而承受国内统治威望与合法性的严重损失。该事件反映了半岛上宗教、政治联盟瞬息万变的态势。

**完整事件代码**：
```pdx
flavor_cas_rio_salado.3 = { #Granadas response
	type = country_event
	title = flavor_cas_rio_salado_response.34.title
	desc = flavor_cas_rio_salado_response.34.desc
	
	fire_only_once = yes
	
	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		#event_illustration_estate_background_effect = { background = type:army }

		c:MOR = {
			save_scope_as = target_ally
		}
		c:CAS = {
			save_scope_as = target_enemy
		}
	}

	option = {
		name = flavor_cas_rio_salado_response.34.a

		if = {
			limit = {
				NOT = {
					is_allied_with = { target = c:MOR }
				}
			}
			create_relation = {
				first = this
				second = c:MOR
				type = relation_type:alliance
			}
		}
		else_if = {
			limit = {
				is_allied_with = { target = c:MOR }
			}
			add_opinion = { target = c:MOR modifier = opinion_diplomatic_move }
		}
	}

	option = {
		name = flavor_cas_rio_salado_response.34.b

		add_prestige = prestige_extreme_penalty
		add_legitimacy = legitimacy_extreme_penalty

	}
}
```