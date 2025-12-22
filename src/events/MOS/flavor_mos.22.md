## flavor_mos.22 莫斯科公国/俄罗斯的军事改革

**时间范围**：1390.1.1 - 1450.1.1（每月 1% 概率触发）

**触发条件**：
- 国家为 `MOS`（莫斯科公国）或 `RUS`（俄罗斯）。
- 国家未处于战争状态。
- 国家拥有统治者。
- 统治者行政能力（`adm`）≥ 50 **或** 内阁中有任一角色的行政能力（`adm`）≥ 50。
- 国家等级 **不是** 帝国（`country_rank:rank_empire`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 启用“拉兹里亚德尼”改革（设置变量 `razriadnyi = 1`）。
  - AI选择权重因子：1。
- **选项 B**：
  - 社会价值观向“中央集权 vs 地方分权”的右侧移动（即加强中央集权）。
  - 农民阶层满意度获得显著提升（`estate_satisfaction_severe_bonus`）。
  - AI选择权重因子：0.5。

**背景介绍**：
在14世纪末至15世纪中叶，莫斯科公国（及其继承者俄罗斯）在相对和平的时期，面临国家治理与军事组织现代化的需求。此事件模拟了当时统治精英（无论是君主本人还是其能干的顾问）推动军事与行政改革的决策点。历史路径（选项A）指向了建立“拉兹里亚德尼”制度，这是一种基于土地授予的军事服役体系，为后来俄罗斯常备军的形成奠定了基础。另一选项则代表了强化中央权威并安抚农民阶层的替代路线。

**完整事件代码**：
```pdx
flavor_mos.22 = {
	hide_portraits = no
	type = country_event
	fire_only_once = yes
	title = flavor_mos.22.title
	desc = flavor_mos.22.desc
	image = "gfx/interface/illustrations/institutions/banking.dds"

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1390.1.1
		to = 1450.1.1
		monthly_chance = 1
	}

	trigger = {

		at_war = no
		has_ruler = yes
		OR = {
			ruler = {
				adm >= 50
			}
			any_cabinet_character ?= {
				adm >= 50
			}
		}

		NOT = {
			country_rank = country_rank:rank_empire
		}

	}

	immediate = {

		capital = {
			save_scope_as = target_location
		}

		ruler = {
			save_scope_as = target_character
		}

	}

	option = {
		name = flavor_mos.22.a
		historical_option = yes

		custom_tooltip = {
			text = enable_razriadnyi_reform
			set_variable = { name = razriadnyi value = 1 }
		}

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.22.b

		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_right
		}

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_bonus }

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.22.historical_info

}
```