## flavor_mos.81 大宫殿衙门

**时间范围**：1610.1.1 - 1647.1.1，每月 5% 概率触发

**触发条件**：
- 国家已采用政府改革：`prikazi_reform`（衙门改革）。
- 国家已采用政策：`non_possessors`（非占有派）。
- 省份 `nizhny_novgorod`（下诺夫哥罗德）的拥有者和控制者均为本国。

**关键效果**：
- **选项 A (历史选项)**：
  - 启用内阁行动 `enable_bolshogo_dvortsa_cabinet_action`。
  - 设置变量 `bolshogo_dvortsa_prikaz_established` 为 1。
  - 将创建的人物亚历山大·利沃夫（Alexander Lvov）移至本国。
- **选项 B**：
  - 秘密处决人物亚历山大·利沃夫。
  - 获得少量威望加成。
  - 为 `clergy_estate`（教士阶层）增加大量阶层满意度。

**背景介绍**：
该事件反映了17世纪早期莫斯科公国/俄罗斯在特定改革和政策背景下，于下诺夫哥罗德地区进行行政或军事机构调整的可能性。事件核心围绕创建一位名为亚历山大·利沃夫的军事能力突出的人物，并涉及建立“大宫殿衙门”这一机构。历史选项指向接纳此人物与机构改革，而另一选项则可能代表拒绝改革以安抚宗教势力。

**完整事件代码**：
```pdx
flavor_mos.81 = {
	type = country_event

	title = flavor_mos.81.title
	desc = flavor_mos.81.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1610.1.1
		to = 1647.1.1
		monthly_chance = 5
	}
	illustration_tags = {
		10 = regular
		10 = interior
	}

	trigger = {

		has_reform = government_reform:prikazi_reform

		has_policy = non_possessors

		location:nizhny_novgorod = {
			owner = root
			controller = root
		}

	}

	immediate = {

		capital = { save_scope_as = target_location }

		create_character = {
			first_name = name_alexander
			last_name = Lvov
			estate = estate_type:nobles_estate
			adm = 66
			dip = 21
			mil = 90
			birth_date = 1580.1.1
			birth_location = location:moscow
			save_scope_as = alexander_lvov
			script = mos_alexander_lvov
			create_in_limbo = yes
		}
		event_illustration_government_estate_effect = yes

	}

	option = {
		name = flavor_mos.81.a
		historical_option = yes

		custom_tooltip = {
			text = enable_bolshogo_dvortsa_cabinet_action
			set_variable = { name = bolshogo_dvortsa_prikaz_established value = 1 }
		}
		scope:alexander_lvov = { move_country = root }

		ai_chance = {
			factor = 1
		}

	}

	option = {
	name = flavor_mos.81.b

		hidden_effect = { kill_character_silently = scope:alexander_lvov }

		add_prestige = prestige_mild_bonus

		add_estate_satisfaction = { type = estate_type:clergy_estate
			value = estate_satisfaction_severe_bonus
		}

		custom_tooltip = flavor_mos.81.tt2

		ai_chance = {
			factor = 0.5
		}

	}

	historical_info = flavor_mos.81.historical_info

}
```