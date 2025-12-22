## flavor_mos.71 外交衙门（Posolsky Prikaz）的建立

### 时间范围
**1550.1.1 - 1590.1.1**，在此期间内，每月有 **5%** 的概率触发此事件。

### 触发条件
- 角色 `mos_ivan_viskovatiy`（伊凡·维斯科瓦蒂）必须 **存活** 且 **在政府内阁中**。
- 国家必须拥有政府改革 **`prikazi_reform`**（衙门/普里卡兹改革）。

### 关键效果
**选项 A：`flavor_mos.71.a`**
- **（历史选项）**
- 启用 `posolsky_prikaz`（外交衙门）相关的内阁行动。
- 设置变量 `posolsky_prikaz_established = 1`，标志着外交衙门已建立。

**选项 B：`flavor_mos.71.b`**
- 获得 **少量政府点数**。
- 国家政策倾向 **略微转向孤立主义**。

### 背景介绍
此事件反映了16世纪中后期莫斯科大公国（后为俄罗斯沙皇国）中央集权与行政专业化进程中的一个关键节点。在伊凡四世（雷帝）统治时期，随着领土扩张和对外交往日益复杂，原有的“衙门”行政体系需要进一步细分和专业化。伊凡·维斯科瓦蒂作为当时重要的外交官和政府官员，其推动建立了专门负责外交事务的“外交衙门”（Posolsky Prikaz）。这一机构的设立，标志着俄罗斯外交事务管理走向制度化，是国家行政体系现代化和应对日益增长的欧洲及东方外交需求的重要步骤。

### 完整事件代码
```plaintext
flavor_mos.71 = {
	type = country_event

	title = flavor_mos.71.title
	desc = flavor_mos.71.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1550.1.1
		to = 1590.1.1
		monthly_chance = 5
	}

	trigger = {

		character:mos_ivan_viskovatiy ?= {
			is_alive = yes
			in_cabinet = yes
		}

		has_reform = government_reform:prikazi_reform

	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		capital = { save_scope_as = target_location }

		character:mos_ivan_viskovatiy ?= {
			save_scope_as = ivan_viskovatiy
		}
	}

	option = {
		name = flavor_mos.71.a
		historical_option = yes

		custom_tooltip = {
			text = enable_posolsky_cabinet_action
			set_variable = { name = posolsky_prikaz_established value = 1 }
		}

	}

	option = {
	name = flavor_mos.71.b

		add_government_power = government_power_mild_bonus

		nudge_towards_isolationism = yes

	}

	historical_info = flavor_mos.71.historical_info

}
```