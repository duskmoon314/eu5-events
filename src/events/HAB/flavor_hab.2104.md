## flavor_hab.2104 亚当·弗兰蒂谢克·科拉尔改革

**时间范围**：1750.1.1 - 1760.1.1（每月 1% 概率）

**触发条件**：
- 神圣罗马帝国（`international_organization:hre`）及其皇帝国（`international_organization:hre.leader_country`）存在。
- 满足以下任一条件：
  - 在斯洛伐克地区（`area:slovakia_area`）拥有至少 20 个地块。
  - 国家文化构成中，斯洛伐克文化（`culture:slovak`）的占比大于 0。

**关键效果**：
- **选项 A (历史选项)**：
  - 将创建的斯洛伐克学者人物（亚当·弗兰蒂谢克·科拉尔）引入我国。
  - 教士阶层满意度大幅下降（`estate_satisfaction_severe_penalty`）。
  - 社会价值观变化：
    - 中央化 vs 地方分权：向中央化方向移动（`societal_value_move_to_left`）。
    - 传统主义 vs 创新：向创新方向移动（`societal_value_move_to_right`）。
- **选项 B**：
  - 教士阶层满意度小幅提升（`estate_satisfaction_mild_bonus`）。
  - 社会价值观变化：
    - 中央化 vs 地方分权：向地方分权方向移动（`societal_value_move_to_right`）。
    - 传统主义 vs 创新：向传统主义方向移动（`societal_value_move_to_left`）。
  - 隐藏效果：静默处决（`kill_character_silently`）创建的学者人物。

**背景介绍**：
该事件模拟了18世纪中叶，哈布斯堡君主国（奥地利）治下的斯洛伐克学者亚当·弗兰蒂谢克·科拉尔（Adam František Kollár）所倡导的改革。科拉尔作为启蒙运动思想家，其主张涉及中央集权、教育改革和宗教宽容，这些改革理念在加强君主权威、推动社会现代化的同时，也常常触动教士等传统阶层的利益。事件反映了哈布斯堡帝国在整合多民族领土、平衡传统与革新时所面临的抉择。

**完整事件代码**：
```pdxscript
flavor_hab.2104 = { #Reforms of Adam František Kollár - formerly flavor_hab.89
	type = country_event
	title = flavor_hab.2104.title
	desc = flavor_hab.2104.desc

	fire_only_once = yes

	historical_info = flavor_hab.2104.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1750.1.1
		to = 1760.1.1
		monthly_chance = 1
	}

	trigger = {
		exists = international_organization:hre
		exists = international_organization:hre.leader_country
		OR = {
			any_owned_location = {
				area = area:slovakia_area
				count >= 20
			}
			"culture_percentage_in_country(culture:slovak)" > 0
		}
	}

	immediate = {
		create_character = {
			first_name = name_adam.name_francis
			last_name = kollar_last_name
			birth_date = 1718.1.1
			birth_location = location:oravsky_podzamok
			estate = estate_type:burghers_estate
			adm = { 60 80 }
			dip = { 70 85 }
			mil = { 20 40 }
			culture = culture:slovak
			save_scope_as = target_character
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_hab.2104.a
		historical_option = yes
        scope:target_character = {
            move_country = root
        }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_severe_penalty }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_left }
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_right
		}
	}

	option = {
		name = flavor_hab.2104.b
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_move_to_right }
		change_societal_value = {
			type = traditionalist_vs_innovative
			value = societal_value_move_to_left
		}
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```