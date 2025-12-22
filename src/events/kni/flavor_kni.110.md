## flavor_kni.110 骑士团世俗化危机

**时间范围**：1337.1.1 - 1400.1.1（每月 5% 概率）

**触发条件**：
- 国家政府类型为“神权制”
- 国家未处于战争状态
- 国家宗教为“天主教”
- 耶路撒冷地区的所有者不属于基督教宗教组

**关键效果**：
- **选项 A (flavor_kni.110.a)**：
  - 获得“陆军传统”的终极增益
  - **历史选项**：教皇国（PAP）将非静默触发事件 `flavor_kni.111`

- **选项 B (flavor_kni.110.b)**：
  - **触发前提**：政府类型不是“共和制”
  - 社会价值观“中央化 vs 去中央化”大幅向左移动
  - 稳定性遭受极端惩罚
  - 与教皇国（PAP）的关系因“世俗化骑士团”修正而降低100点
  - 首都获得持续20年的“繁荣首都”修正
  - 设置变量 `kni_receive_events_about_building_capital_variable`，使骑士团（KNI）收到关于建设首都的更强力事件

- **选项 C (flavor_kni.110.c)**：
  - 稳定性获得轻微增益
  - 政府权力获得轻微增益

**背景介绍**：
作为一支以收复圣地为核心使命的天主教军事修会，当耶路撒冷落入非基督徒之手时，骑士团面临着严峻的信仰与生存考验。是继续寻求教皇的支持以维持其神圣使命，还是为了生存与发展而走向世俗化，亦或是采取折中路线，这一抉择将深刻影响骑士团的未来走向。

**完整事件代码**：
```plaintext
flavor_kni.110 = {
	hide_portraits = yes
	type = country_event
	title = flavor_kni.110.title
	desc = flavor_kni.110.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = KNI
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		government_type = government_type:theocracy
		at_war = no
		religion = religion:catholic
		location:jerusalem = {
			owner = {
				NOT = { religion.group = religion_group:christian }
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:PAP = { save_scope_as = target_pope_country }
		ruler ?= { save_scope_as = target_character }
		location:jerusalem.owner = { save_scope_as = target_country }
	}

	option = {
		name = flavor_kni.110.a

		custom_tooltip = pap_gets_flavor_kni.111_tt
		hidden_effect = {
			c:PAP = { trigger_event_non_silently = flavor_kni.111 }
		}

		add_army_tradition = army_tradition_ultimate_bonus
	}

	option = {
		name = flavor_kni.110.b

		trigger = {
			government_type != government_type:republic
		}
		change_societal_value = { type = centralization_vs_decentralization value = societal_value_large_move_to_left }
		add_stability = stability_extreme_penalty
		custom_tooltip = lose_100_opinion_with_pope_tt
		hidden_effect = {
			add_opinion = {
				target = c:PAP
				modifier = secularized_order
			}
			reverse_add_opinion = {
				target = c:PAP
				modifier = secularized_order
			}
		}
		capital = {
			add_location_modifier = {
				modifier = flourishing_capital_modifier
				years = 20
				mode = add_and_extend
			}
		}

		custom_tooltip = kni_receive_stronger_events_about_building_capital_tt
		set_variable = kni_receive_events_about_building_capital_variable
	}

	option = {
		name = flavor_kni.110.c
		add_stability = stability_mild_bonus
		add_government_power = government_power_mild_bonus
	}
}
```