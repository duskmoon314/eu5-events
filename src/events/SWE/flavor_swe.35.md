## flavor_swe.35 瑞典议会中的帽党与礼帽党

**时间范围：** 无特定日期范围（动态事件），每月触发概率未指定 (`monthly_chance` 未定义）

**触发条件：**
*   国家标签为瑞典 (`tag = SWE`)。
*   已采用政府改革“自由时代” (`has_reform = government_reform:swe_age_of_freedom`)。
*   法国 (`c:FRA`) 和俄罗斯 (`c:RUS`) 国家存在。
*   未拥有变量 `swe_parliament_cooldown`（即该事件未在最近一年内触发过）。

**关键效果：**
*   **选项 A (flavor_swe.35.a):**
    *   **对法关系：** 法国获得对瑞典的“瑞典礼帽党”好感度修正。
    *   **对俄关系：** 俄罗斯获得对瑞典的“被侮辱”宣战理由。
    *   **社会价值观：** 社会价值观“好战 vs 和解”小幅向左移动（向好战方向）。
    *   **条件性效果：** 若当前时代为“宗教改革时代”或更晚，社会价值观“重商主义 vs 自由贸易”小幅向左移动（向重商主义方向）。
    *   **军事：** 增加少量陆军传统。
*   **选项 B (flavor_swe.35.b):**
    *   **对俄关系：** 俄罗斯获得对瑞典的“瑞典帽党”好感度修正。
    *   **对法关系：** 法国获得对瑞典的“被侮辱”宣战理由。
    *   **社会价值观：** 社会价值观“好战 vs 和解”小幅向右移动（向和解方向）。
    *   **条件性效果：** 若当前时代为“宗教改革时代”或更晚，社会价值观“重商主义 vs 自由贸易”小幅向右移动（向自由贸易方向）。
    *   **威望：** 增加少量威望。

**背景介绍：**
此事件模拟了瑞典“自由时代”（1719-1772年）议会政治的特征。在这一时期，瑞典王权衰弱，议会（Riksdag）权力增强，形成了两大主要派系：“礼帽党”（Hattarna）和“帽党”（Mössorna）。礼帽党主张积极的外交政策，倾向于与法国结盟并推行重商主义；而帽党则更为谨慎，倾向于与俄罗斯保持良好关系并支持更自由的经济政策。该事件迫使瑞典在两大强国之间做出外交抉择，其决定将影响国内的政治倾向和社会价值观。

**完整事件代码：**
```eu5
flavor_swe.35 = {
	type = country_event
	title = flavor_swe.35.title
	desc = flavor_swe.35.desc
	historical_info = flavor_swe.35.historical_info

	trigger = {
		tag = SWE
		has_reform = government_reform:swe_age_of_freedom
		country_exists = c:FRA
		country_exists = c:RUS
		NOT = { has_variable = swe_parliament_cooldown }
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		set_variable = { name = swe_parliament_cooldown value = 1 days = 365 }
	}

	option = {
		name = flavor_swe.35.a
		c:FRA = {
			add_opinion = { target = root modifier = swedish_hats }
		}
		c:RUS = {
			add_casus_belli = {	target = c:SWE	type = casus_belli:cb_insulted_us	}
		}

		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_tiny_move_to_left }
		if = {
			limit = {
				current_age_or_later = { age = age_4_reformation }
			}
			change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_tiny_move_to_left }
		}
		add_army_tradition = army_tradition_mild_bonus
	}
	option = {
		name = flavor_swe.35.b
		c:RUS = {
			add_opinion = { target = root modifier = swedish_caps }
		}
		c:FRA = {
			add_casus_belli = {	target = c:SWE	type = casus_belli:cb_insulted_us	}
		}
		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_tiny_move_to_right }
		if = {
			limit = {
				current_age_or_later = { age = age_4_reformation }
			}
			change_societal_value = { type = mercantilism_vs_free_trade value = societal_value_tiny_move_to_right }
		}

		add_prestige = prestige_mild_bonus
	}
}
```