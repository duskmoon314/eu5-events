## flavor_bav.1 巴伐利亚选帝侯的效忠

**时间范围**：1337.1.1 - 1837.1.1，每月 20% 概率触发

**触发条件**：
- 国家为神圣罗马帝国（HRE）成员。
- 国家在神圣罗马帝国内拥有“选帝侯”特殊地位。
- 国家拥有统治者。

**关键效果**：
- **选项 A (flavor_bav.1.a)**：
  - 支付相当于巴伐利亚（BAV）4个月贸易与税收总收入的金币。
  - 获得少量威望加成。
  - 贵族、市民、教士阶层满意度获得微弱提升。
- **选项 B (flavor_bav.1.b)**：
  - 获得少量威望惩罚。

**背景介绍**：
作为神圣罗马帝国的重要选帝侯，巴伐利亚公爵在帝国政治中扮演着关键角色。此事件模拟了选帝侯向帝国皇帝表达忠诚或保持距离的抉择，这一决定不仅影响其在国内各阶层中的声望，也关系到其与帝国中央的关系及财政状况。

**完整事件代码**：
```pdx
flavor_bav.1 = {
	type = country_event

	title = flavor_bav.1.title
	desc = flavor_bav.1.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BAV
		from = 1337.1.1
		to = 1837.1.1
		monthly_chance = 20
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		international_organization:hre = {
			country_has_special_status = {
				type = special_status:elector
				country = ROOT
			}

		}
		has_ruler = yes
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		international_organization:hre = {
			leader_country = {
				ruler ?= {
					save_scope_as = hre_emperor
				}
			}
		}
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_bav.1.a
		add_gold = { value = c:BAV.monthly_income_trade_and_tax multiply = -4.00 }
		add_prestige = prestige_mild_bonus
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_weak_bonus }
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_weak_bonus }
	}
	option = {
		name = flavor_bav.1.b
		add_prestige = prestige_weak_penalty
	}
}
```