## flavor_cas.9 1812年宪法

### 时间范围
1780.1.1 - 1837.1.1，每月 2% 概率触发

### 触发条件
- 政府类型为君主制
- 正统性 ≤ 60
- 拥有统治者
- 已通过法律：权力分配法
- 议会类型 **不是** 宪政议会
- 拥有议会系统修正

### 关键效果
**选项 A (flavor_cas.9.a)**
- 设置议会类型为：宪政议会
- 增加大量正统性

**选项 B (flavor_cas.9.b)**
- 大幅降低稳定度

### 背景介绍
此事件模拟了西班牙在拿破仑战争期间及之后，围绕1812年《加的斯宪法》的政治斗争。该宪法是西班牙第一部现代自由主义宪法，旨在建立君主立宪制，限制王权，并设立民选议会。事件反映了在君主制合法性动摇、议会系统已存在但尚未宪政化的背景下，国家面临的选择：是采纳这部激进的自由主义宪法，向宪政议会转型并提升统治合法性，还是拒绝变革，承受由此引发的政治动荡与稳定度下降。

### 完整事件代码
```plaintext
flavor_cas.9 = { #Constitution of 1812
	type = country_event
	title = flavor_cas.9.title
	desc = flavor_cas.9.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1780.1.1
		to = 1837.1.1
		monthly_chance = 2
	}

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_government_estate_effect = yes
	}
	
	trigger = {
		government_type = government_type:monarchy
		legitimacy <= 60
		has_ruler = yes
		has_law = distribution_of_power_law
		NOT = {
			parliament_type = parliament_type:constitutional_parliament
		}
		modifier:has_a_parliamentary_system = yes
	}

	option = {
		name = flavor_cas.9.a

		set_parliament_type = parliament_type:constitutional_parliament
		add_legitimacy = legitimacy_severe_bonus
	}

	option = {
		name = flavor_cas.9.b

		add_stability = stability_extreme_penalty
	}
}
```