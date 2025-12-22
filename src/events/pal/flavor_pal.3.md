## flavor_pal.3 普法尔茨迁都曼海姆

**时间范围**：1700.1.1 - 1750.12.31，每月 5% 概率触发

**触发条件**：
- 国家拥有并定都于海德堡（`location:heidelberg`）。
- 国家宗教为天主教（`religion:catholic`）。
- 海德堡地区的优势宗教（`dominant_religion`）**不是**天主教。
- 国家拥有统治者（`has_ruler = yes`）。

**关键效果**：
- **选项 A (历史选项)**：
  - 将海德堡地区重命名为曼海姆（`rename_location = mannheim`）。
  - 获得少量稳定度惩罚（`add_stability = stability_mild_penalty`）。
  - 获得少量威望奖励（`add_prestige = prestige_mild_bonus`）。
- **选项 B**：
  - 获得少量稳定度奖励（`add_stability = stability_mild_bonus`）。
  - 获得少量威望惩罚（`add_prestige = prestige_mild_penalty`）。

**背景介绍**：
该事件模拟了历史上普法尔茨选帝侯卡尔三世·菲利普于1720年将宫廷从海德堡迁往曼海姆的决定。迁都的背景与宗教冲突有关，特别是海德堡地区新教势力与信奉天主教的统治者之间的矛盾。将首都迁至曼海姆，既是出于政治和宗教上的考量，也旨在建立一个更符合统治者意志的新权力中心。

**完整事件代码**：
```plaintext
flavor_pal.3 = {
	type = country_event
	title = flavor_pal.3.title
	desc = flavor_pal.3.desc
	historical_info = flavor_pal.3.historical_info
	fire_only_once = yes

	dynamic_historical_event = {
		tag = PAL
		from = 1700.1.1
		to = 1750.12.31
		monthly_chance = 5
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	trigger = {
		owns = location:heidelberg
		capital = location:heidelberg
		religion = religion:catholic
		location:heidelberg = {
			NOT = { dominant_religion = religion:catholic }
		}
		has_ruler = yes
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
		ruler ?= {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_pal.3.a
		historical_option = yes
		location:heidelberg = {
			rename_location = mannheim
		}
		add_stability = stability_mild_penalty
		add_prestige = prestige_mild_bonus
	}

	option = {
		name = flavor_pal.3.b
		add_stability = stability_mild_bonus
		add_prestige = prestige_mild_penalty
	}
}
```