## flavor_tur.117 [雄心勃勃的统治者之名]的改革

**时间范围**：1537.1.1 - 1737.1.1（每月 10% 概率触发）

**触发条件**：
- 国家必须拥有统治者。
- 当前统治者的行政能力（`adm`）必须大于或等于 50。
- 满足以下条件之一：
  1. 社会价值观“中央集权 vs 地方分权”大于 0。
  2. 社会价值观“贵族政治 vs 财阀政治”大于 0 **且** 社会价值观“中央集权 vs 地方分权”不小于 70。
  3. 国家稳定度小于 0 **且** 社会价值观“中央集权 vs 地方分权”不小于 70。

**关键效果**：
- **选项 A (历史选项)**：
  - 有 40% 概率触发“非常成功的政变”：
    - 社会价值观“中央集权 vs 地方分权”大幅向左移动（增加中央集权）。
    - 获得少量威望加成。
    - 承受少量稳定度惩罚。
  - 有 60% 概率触发“较为成功的政变”：
    - 社会价值观“中央集权 vs 地方分权”小幅向左移动（增加中央集权）。
    - 承受严重稳定度惩罚。
  - 获得少量政府力量。
  - 社会价值观“贵族政治 vs 财阀政治”极小幅向左移动（增加贵族政治）。
  - 如果同时满足以下条件，将在 100 到 200 天后静默触发事件 `flavor_tur.118`：
    - 政府力量小于 50 **或** 稳定度小于 50 **或** 贵族阶层满意度低于 0.5。
    - 已拥有“发现耶尼切里军团”的科技。

- **选项 B**：
  - 获得少量稳定度加成。
  - 当前统治者（`ambitious_ruler`）的行政能力（`adm`）永久增加 3 点。

- **选项 C**：
  - **前提条件**：国家必须拥有继承人。
  - 让位给继承人，使其成为新统治者。
  - 承受少量稳定度惩罚。

**背景介绍**：
在奥斯曼帝国（TUR）的特定历史时期（1537年至1737年），一些能力出众、雄心勃勃的统治者可能会尝试推行旨在加强中央集权和巩固贵族权力的改革。这些改革往往伴随着政治风险，可能引发内部权力结构的调整甚至动荡，其成功与否取决于统治者的手腕、国家的稳定状况以及既得利益集团（如耶尼切里军团）的反应。

**完整事件代码**：
```pdx
flavor_tur.117 = { #The Reforms of [ambitious_ruler.GetName]
	type = country_event
	title = flavor_tur.117.title
	desc = flavor_tur.117.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1737.1.1
		monthly_chance = 10
	}

	historical_info = flavor_tur.117.historical_info

	trigger = {


		has_ruler = yes

		ruler = {
			adm >= 50
		}

		OR = {
			societal_value:centralization_vs_decentralization > 0
			AND = {
				societal_value:aristocracy_vs_plutocracy > 0
				NOT = { societal_value:centralization_vs_decentralization < 70 }
			}
			AND = {
				stability < 0
				NOT = { societal_value:centralization_vs_decentralization < 70 }
			}
		}
	}


	immediate =  {

		root.ruler = { save_scope_as = ambitious_ruler }

		root.ruler = {
			set_variable = ruler_at_time_of_tur_117
		}
	}

	option = {
		name = flavor_tur.117.a

		historical_option = yes

		random_list = {

			40 = {
				custom_tooltip = very_successful_coup.tt
				change_societal_value = {
    				type = centralization_vs_decentralization
    				value = societal_value_large_move_to_left
    			}
    			add_prestige = prestige_mild_bonus
    			add_stability = stability_mild_penalty
			}
			60 = {
				custom_tooltip = somewhat_successful_coup.tt
				change_societal_value = {
    				type = centralization_vs_decentralization
    				value = societal_value_minor_move_to_left
    			}
    			add_stability = stability_severe_penalty
			}
		}

		add_government_power = government_power_weak_bonus

		change_societal_value = {
    		type = aristocracy_vs_plutocracy
    		value = societal_value_tiny_move_to_left
    	}

    	if = {
    		limit = {
    			AND = {
    				OR = {
    					government_power < 50
    					stability < 50
    					estate_satisfaction:nobles_estate < 0.5
    				}
    				has_advance = a_discovery_janissaries_advance
    			}
    		}
			root = {
				trigger_event_silently = {
					id = flavor_tur.118
					days = { 100 200 }
				}
    		}
    	}
	}

	option = {
		name = flavor_tur.117.b

		add_stability = stability_mild_bonus

		scope:ambitious_ruler = {
			add_adm = 3
		}
	}

	option = {
		name = flavor_tur.117.c

		trigger = {
			has_heir = yes
		}

		set_new_ruler = heir

		add_stability = stability_mild_penalty
	}
}
```