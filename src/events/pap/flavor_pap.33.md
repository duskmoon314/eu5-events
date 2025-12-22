## [flavor_pap.33] 教皇国事件

### 时间范围
**1350.1.1 - 1350.12.31**，每月 **100%** 概率触发。

### 触发条件
- 国家拥有罗马（Rome）地区。
- 国家拥有统治者。

### 关键效果
- **选项 A (flavor_pap.33.a)**
  - **历史选项**：是
  - 增加少量虔诚度（devotion_mild_bonus）。
  - 增加少量宗教影响力（religious_influence_mild_bonus）。
  - 增加教士阶层少量满意度（estate_satisfaction_mild_bonus）。

- **选项 B (flavor_pap.33.b)**
  - 获得金币，效果规模为2倍（change_gold_effect）。
  - 罗马（Rome）地区获得少量繁荣度（prosperity_weak_bonus）。

### 背景介绍
该事件描绘了1350年教皇国在拥有罗马并存在统治者的背景下，面临的一个关键决策时刻。事件提供了两个选项：一个侧重于通过宗教和阶层管理来巩固内部稳定（被标记为历史选项），另一个则侧重于通过经济手段和地区发展来增强国力。这反映了中世纪晚期教廷在精神权威与世俗财富之间寻求平衡的典型处境。

### 完整事件代码
```plaintext
flavor_pap.33 = {
	type = country_event
	fire_only_once = yes
	title = flavor_pap.33.title
	desc = flavor_pap.33.desc

	historical_info = flavor_pap.33.historical_info

	dynamic_historical_event = {
		tag = PAP
		from = 1350.1.1
		to = 1350.12.31
		monthly_chance = 100
	}

	trigger = {
		owns = location:rome
		has_ruler = yes
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler = {
			save_scope_as = target_ruler
		}
	}

	option = {
		name = flavor_pap.33.a
		historical_option = yes
		add_devotion = devotion_mild_bonus
		add_religious_influence = religious_influence_mild_bonus
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
	}
	option = {
		name = flavor_pap.33.b
		change_gold_effect = { scale = 2 }
		location:rome = {
			change_prosperity = prosperity_weak_bonus
		}
	}
}
```