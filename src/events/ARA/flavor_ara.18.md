## flavor_ara.18 阿拉贡的变革

**时间范围**：1590.1.1 - 1650.1.1 (每月 1% 概率)

**触发条件**：
- 国家拥有特权 `estate_privilege:justicia_de_aragon`。
- 国家拥有特权 `estate_privilege:formalized_oath`。
- 贵族阶层 (`estate_type:nobles_estate`) 的权力 (`estate_power`) 大于 0.7。
- 国家拥有统治者 (`has_ruler = yes`)。
- 社会价值观中的“中央集权 vs 地方分权” (`societal_value:centralization_vs_decentralization`) 小于 25。
- 国家完全控制阿拉贡地区 (`area:aragon_area`)。

**关键效果**：
- **选项 A (历史选项)**：
  - 名称：`flavor_ara.18.a`
  - 效果：
    - 增加严重稳定性惩罚 (`add_stability = stability_severe_penalty`)。
    - 撤销特权 `estate_privilege:justicia_de_aragon` 和 `estate_privilege:formalized_oath`。
    - 将社会价值观“中央集权 vs 地方分权”向“地方分权”方向移动 (`value = societal_value_move_to_left`)。
    - 贵族阶层满意度受到严重惩罚 (`add_estate_satisfaction = estate_satisfaction_severe_penalty`)。
    - 在阿拉贡地区 (`area:aragon_area`) 内，所有属于本国 (`owner = root`) 的贵族人口 (`pop_type:nobles`) 将：
      - 获得极端满意度惩罚 (`add_pop_satisfaction = pop_satisfaction_ultimate_penalty`)。
      - 改变其效忠对象为事件中生成的叛军 (`change_pop_allegiance = scope:target_rebels`)。
    - 设置变量 `ara_juan_urrea_event`。

- **选项 B**：
  - 名称：`flavor_ara.18.b`
  - 效果：
    - 增加严重的政府权力惩罚 (`add_government_power = government_power_severe_penalty`)。
    - 将社会价值观“中央集权 vs 地方分权”向“中央集权”方向移动 (`value = societal_value_move_to_right`)。
    - 贵族阶层满意度获得轻微加成 (`add_estate_satisfaction = estate_satisfaction_mild_bonus`)。
    - 摧毁事件中生成的叛军 (`destroy_rebel = scope:target_rebels`)。

**背景介绍**：
该事件模拟了16世纪末至17世纪中期，西班牙哈布斯堡王朝试图加强中央集权、削弱阿拉贡地区传统贵族特权（如“阿拉贡大法官”特权）时所引发的冲突。这反映了历史上西班牙君主与阿拉贡等地方法团主义势力之间的紧张关系，最终可能导致贵族叛乱和地方忠诚度的剧烈变化。

**完整事件代码**：
```pdx
flavor_ara.18 = { #The Alterations of Aragon
	type = country_event
	title = flavor_ara.18.title
	desc = flavor_ara.18.desc
	historical_info = flavor_ara.18.historical_info

	dynamic_historical_event = {
		tag = ARA
		tag = SPA
		from = 1590.1.1
		to = 1650.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_rebel = {
			category = estate
			estate = nobles_estate
			name = aragonese_loyalist_rebels
			save_scope_as = target_rebels
		}
	}

	trigger = {
		has_estate_privilege = estate_privilege:justicia_de_aragon
		has_estate_privilege = estate_privilege:formalized_oath
		"estate_power(estate_type:nobles_estate)" > 0.7
		has_ruler = yes
		societal_value:centralization_vs_decentralization < 25
		own_entire_area = area:aragon_area
	}

	fire_only_once = yes

	option = {
		name = flavor_ara.18.a
		historical_option = yes
		add_stability = stability_severe_penalty
		revoke_estate_privilege = estate_privilege:justicia_de_aragon
		revoke_estate_privilege = estate_privilege:formalized_oath
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_severe_penalty
		}
		custom_tooltip = {
			text = flavor_ara.18.a.tt
			every_owned_location = {
				limit = {
					area = area:aragon_area
				}
				every_pop = {
					limit = {
						owner = root
						pop_type = pop_type:nobles
					}
					add_pop_satisfaction = pop_satisfaction_ultimate_penalty
					change_pop_allegiance = scope:target_rebels
				}
			}
		}
		set_variable = ara_juan_urrea_event
	}

	option = {
		name = flavor_ara.18.b
		add_government_power = government_power_severe_penalty
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate
			value = estate_satisfaction_mild_bonus
		}
		destroy_rebel = scope:target_rebels
	}
}
```