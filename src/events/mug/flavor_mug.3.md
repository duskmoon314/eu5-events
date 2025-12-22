## [flavor_mug.3] 莫卧儿帝国行政改革

### 时间范围
**1500.1.1 - 1700.1.1**，每月有 **1%** 的概率触发。

### 触发条件
- 国家总人口 **大于等于 300**。

### 关键效果
**选项 A：`flavor_mug.3.a`**
- 解锁政府改革：`subah_organization_reform`（苏巴组织改革）。
- 立即采用政府改革：`subah_organization_reform`。

**选项 B：`flavor_mug.3.b`**
- 增加 **中等程度的合法性**。

### 背景介绍
此事件模拟了莫卧儿帝国在16至17世纪期间，随着帝国人口增长和国家治理需求，可能进行的行政体系改革。其中一个选项指向建立或完善“苏巴”（省）组织体系，这是莫卧儿帝国标志性的地方行政管理改革，旨在加强中央对广阔领土的控制。另一个选项则侧重于通过传统手段巩固统治者的合法性。

### 完整事件代码
```plaintext
flavor_mug.3 = {
	type = country_event
	title = flavor_mug.3.title
	desc = flavor_mug.3.desc

	dynamic_historical_event = {
		tag = MUG
		from = 1500.1.1
		to = 1700.1.1
		monthly_chance = 1
	}
	illustration_tags = {
		10 = exterior
		10 = regular
	}

	fire_only_once = yes

	trigger = {
		total_population >= 300
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_mug.3.a

		unlock_government_reform_effect = {
			type = subah_organization_reform
		}

		add_replacing_gov_reform = {
			reform = government_reform:subah_organization_reform
		}
	}

	option = {
		name = flavor_mug.3.b

		add_legitimacy = legitimacy_mild_bonus
	}
}
```