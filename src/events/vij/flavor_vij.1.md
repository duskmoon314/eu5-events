## flavor_vij.1 维贾亚纳加尔语言与文化融合

### 时间范围
**1337.1.1 - 1400.1.1**，每月 **5%** 概率触发。

### 触发条件
- 国家必须拥有 **泰卢固语** 作为主要或已接受文化。
- 国家必须拥有 **泰米尔语** 作为主要或已接受文化。
- 国家必须拥有 **卡纳达语** 作为主要或已接受文化。

### 关键效果
**选项 A (flavor_vij.1.a):**
- 获得少量威望加成。
- 添加政策：**多语言宫廷**。
- 解锁自定义提示文本 `unlock_vij_language_rights.tt`。

**选项 B (flavor_vij.1.b):**
- 获得少量正统性惩罚。
- 获得少量威望惩罚。
- 为所有文化添加少量文化影响力加成。

### 背景介绍
在14世纪的南印度，维贾亚纳加尔帝国正处于其早期扩张与巩固阶段。帝国疆域内包含了泰卢固、泰米尔和卡纳达等多个主要文化区域。如何有效治理这个多语言、多文化的庞大帝国，平衡不同族群的利益与认同，成为统治者面临的核心挑战。这一事件反映了帝国宫廷在语言政策与文化融合上的关键抉择，其决策将深远影响帝国的内部凝聚力与行政效率。

### 完整事件代码
```plaintext
flavor_vij.1 = {
	type = country_event
	title = flavor_vij.1.title
	desc = flavor_vij.1.desc

	illustration_tags = {
		10 = regular
		10 = interior
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VIJ
		from = 1337.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		has_primary_or_accepted_culture = culture:telugu
		has_primary_or_accepted_culture = culture:tamil
		has_primary_or_accepted_culture = culture:kannadiga
	}

	immediate = {
		unlock_policy_effect = { type = multi_lingual_court }
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_vij.1.a
		add_prestige = prestige_weak_bonus
		add_policy = policy:multi_lingual_court
		custom_tooltip = {
			text = unlock_vij_language_rights.tt
		}
	}

	option = {
		name = flavor_vij.1.b
		add_legitimacy = legitimacy_weak_penalty
		add_prestige = prestige_weak_penalty
		culture = {
			add_cultural_influence = cultural_influence_weak_bonus
		}
	}
}
```