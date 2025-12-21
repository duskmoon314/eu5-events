## flavor_ara.103 阿拉贡的彼得四世编年史

**时间范围**：1370.1.1 - 1400.1.1 （每月 5% 概率）

**触发条件**：
- 角色 `ara_peter_iv_arago` 必须存活。

**关键效果**：
- **选项 A** (`flavor_ara.103.a`)：
    - 改变社会价值观：`centralization_vs_decentralization` 向左移动（趋向中央集权）。
    - 获得大量政府力量 (`government_power_extreme_bonus`)。
- **选项 B** (`flavor_ara.103.b`)：
    - 改变社会价值观：`centralization_vs_decentralization` 向右移动（趋向地方分权）。
    - 获得大量政府力量 (`government_power_extreme_bonus`)。

**背景介绍**：
该事件聚焦于14世纪后期阿拉贡王国的关键君主彼得四世（佩德罗四世）的统治时期。彼得四世以其复杂的国内政治手腕而闻名，尤其是在处理强大的贵族势力与王室中央权威之间的平衡上。此事件模拟了他在位期间可能面临的核心统治抉择：是进一步强化王权、推动中央集权，还是向地方贵族妥协、维持或扩大其自治权力。这两种选择都将深刻影响王国的政治结构和社会发展轨迹。

**完整事件代码**：
```pdx
flavor_ara.103 = { #The Chronicle of Peter IV
	type = country_event
	title = flavor_ara.103.title
	desc = flavor_ara.103.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = ARA
		from = 1370.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		character:ara_peter_iv_arago = { is_alive = yes }
	}
	
	illustration_tags = {
		10 = regular
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:ara_alfonso_iv_arago = {
			save_scope_as = target_character2
		}
		character:ara_peter_iv_arago = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_ara.103.a

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		add_government_power = government_power_extreme_bonus
	}

	option = {
		name = flavor_ara.103.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
		add_government_power = government_power_extreme_bonus
	}
}
```