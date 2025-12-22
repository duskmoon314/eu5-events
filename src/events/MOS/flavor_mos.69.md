## flavor_mos.69 地方长官政策改革

**时间范围**：1540.1.1 - 1640.1.1（每月 1% 概率）

**触发条件**：
- 国家为 **MOS** 或 **RUS**。
- 已启用 `namestnik_policy`（地方长官政策）。
- 当前统治者的行政能力（`adm`）**大于等于 50**。

**关键效果**：
- **选项 A (历史选项)**：
  - 社会价值观 `centralization_vs_decentralization` 向 **左侧**（分权）移动。
  - 增加 **轻度稳定性惩罚**。
- **选项 B**：
  - 增加 **轻度稳定性奖励**。
- **选项 C**：
  - **触发条件**：当前统治者的行政能力（`adm`）**大于等于 75**。
  - 效果：
    - 统治者行政能力（`adm`）**+10**。
    - 社会价值观 `centralization_vs_decentralization` 向 **左侧**（分权）移动。
    - 移除法律 `bureaucracy_law`（官僚制度法）。
    - 设置变量 `reduced_powers_namestnik = 1`（附带自定义提示文本 `disable_namestnik_policy`）。

**背景介绍**：
该事件模拟了16至17世纪莫斯科大公国或俄罗斯在推行“地方长官”（Namestnik）政策时面临的关键抉择。地方长官是沙皇在地方的代表，拥有广泛的行政、司法和军事权力。此政策旨在加强中央对边远地区的控制，但过度集权也可能引发地方贵族的不满和行政僵化。事件反映了统治集团内部关于中央集权与地方分权的持续辩论，以及高效统治者如何通过改革来调整这一平衡，甚至废除与之相关的官僚法律，以适应国家治理的需要。

**完整事件代码**：
```pdx
flavor_mos.69 = {
	type = country_event

	title = flavor_mos.69.title
	desc = flavor_mos.69.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1540.1.1
		to = 1640.1.1
		monthly_chance = 1
	}

	trigger = {

		has_policy = namestnik_policy

		ruler ?= {
			adm >= 50
		}

	}

	immediate = {

		capital = { save_scope_as = target_location }
		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mos.69.a
		historical_option = yes

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}

		add_stability = stability_mild_penalty

	}

	option = {
	name = flavor_mos.69.b

		add_stability = stability_mild_bonus

	}

	option = {
		name = flavor_mos.69.c
		trigger = {
			ruler ?= {
				adm >= 75
			}
		}

		ruler = {
			add_adm = 10
		}

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}

		custom_tooltip = {
			text = disable_namestnik_policy
			set_variable = { name = reduced_powers_namestnik value = 1 }
			remove_law = law:bureaucracy_law
		}

	}

	historical_info = flavor_mos.69.historical_info

}
```