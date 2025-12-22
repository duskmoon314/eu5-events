## flavor_plc.4 萨尔马提亚主义兴起

**时间范围**：1590.1.1 - 1821.1.1（每月 5% 概率触发）

**触发条件**：
- 存在名为 `jan_dlugosz` 的人物。
- 国家 `great_power_score`（列强分数）大于等于 600。
- 社会价值观 `aristocracy_vs_plutocracy`（贵族制 vs 财阀制）小于等于 -90。

**关键效果**：
- **选项 A (`flavor_plc.4.a`)**：
  - 解锁政策 `plc_sarmatism`。
  - 添加政策 `plc_sarmatism`。
  - 为 `nobles_estate`（贵族阶层）增加 `estate_satisfaction_weak_bonus`（阶层满意度小幅加成）。
- **选项 B (`flavor_plc.4.b`)**：
  - 解锁政策 `plc_sarmatism`。

**背景介绍**：
在波兰立陶宛联邦的黄金时代，随着国家实力的增长和贵族阶层影响力的巩固，一种独特的政治文化思潮——萨尔马提亚主义开始兴起。该思潮强调波兰贵族（施拉赤塔）源自古代萨尔马提亚战士的神话血统，以此强化其社会特权地位和独特的政治文化认同。这一事件反映了联邦内部贵族阶层如何利用历史叙事来巩固其政治主导地位，并塑造了联邦独特的贵族民主制形态。

**完整事件代码**：
```pdx
flavor_plc.4 = {
	type = country_event
	title = flavor_plc.4.title
	desc = flavor_plc.4.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = POL
		tag = PLC
		from = 1590.1.1
		to = 1821.1.1
		monthly_chance = 5
	}

	illustration_tags = {
		10 = interior
		10 = regular
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		exists = character:jan_dlugosz
		great_power_score >= 600
		societal_value:aristocracy_vs_plutocracy <= -90
	}

	option = {
		name = flavor_plc.4.a

		unlock_policy_effect = {
			type = plc_sarmatism
		}

		add_policy = policy:plc_sarmatism

		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_weak_bonus
		}
	}

	option = {
		name = flavor_plc.4.b

		unlock_policy_effect = {
			type = plc_sarmatism
		}
	}
}
```