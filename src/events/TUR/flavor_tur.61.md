## [flavor_tur.61] 沉默的仆役

**时间范围**：1437.1.1 - 1537.1.1（每月 5% 概率触发）

**触发条件**：
- 国家已采用政府改革：`enderun_interior_service`（内廷服务）
- 国家允许奴隶制（`has_slavery = yes`）
- 国家首都存在（`exists = capital`）

**关键效果**：
- **选项 A (历史选项)**：
  - 为国家添加名为 `deaf_mute_servants_modifier` 的修正，持续 30 年，模式为叠加并延长（`mode = add_and_extend`）。
- **选项 B**：
  - 为国家增加少量威望（`add_prestige = prestige_mild_bonus`）。

**背景介绍**：
在奥斯曼帝国的内廷服务体系中，存在一种被称为“迪尔西兹”（Dilsiz，意为“哑巴”）的特殊仆役群体。他们通常是聋哑人，被选拔进入宫廷，服务于苏丹和高级官员的私人生活区域。这种安排一方面是基于对聋哑人忠诚与保密性的信任，认为他们无法泄露听到的机密；另一方面也反映了当时宫廷管理中对于特殊职能人员的制度化需求。此事件模拟了奥斯曼帝国宫廷中这一独特制度的建立与影响。

**完整事件代码**：
```pdx
flavor_tur.61 = { #The Silent Service
	type = country_event
	title = flavor_tur.61.title
	desc = flavor_tur.61.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1437.1.1
		to = 1537.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.61.historical_info


	trigger = {
		has_reform = government_reform:enderun_interior_service

		has_slavery = yes

		exists = capital
	}

	immediate = {
		capital = {
			save_scope_as = capital_location
		}

		set_variable = { name = dilsiz value = 1 }
	}

	option = {
		name = flavor_tur.61.a
		historical_option = yes

		add_country_modifier = { modifier = deaf_mute_servants_modifier years = 30 mode = add_and_extend }
	}

	option = {
		name = flavor_tur.61.b

		add_prestige = prestige_mild_bonus
	}

}
```