## [flavor_jap.115] 管领会议强化守护大名间的纽带

### 时间范围
- **起始日期**：1372年1月1日
- **结束日期**：1405年1月1日
- **触发概率**：每月 8% 概率

### 触发条件
- 国家必须拥有统治者。
- 国家必须拥有变量 `jap_integrating_the_shugo`。
- 国家必须拥有变量 `jap_shukuro_kaigi_expanded_clans`。
- 国家必须采用政府改革：`shogunate_kanrei_council`（幕府管领会议）。

### 关键效果
**选项：会议已被证明相当有效。**
- 此选项为 **历史选项**。
- **效果**：
  - 增加大量稳定度（`stability_extreme_bonus`）。
  - 增加大量正统性（`legitimacy_severe_bonus`）。

### 背景介绍
此事件反映了室町幕府时期，通过设立“管领会议”（Kanrei Council）这一机构，幕府试图整合并强化与各地“守护大名”（Shugo Lords）之间的关系。在足利义满将军统治期间（约1372年至1405年），幕府通过制度化的会议，旨在协调守护大名的利益，加强中央对地方的控制，从而巩固幕府权威，促进政治稳定。

### 完整事件代码
```plaintext
flavor_jap.115 = { # Kanrei Council Builds Kinship Among Shugo Lords
	type = country_event
	title = flavor_jap.115.title
	desc = flavor_jap.115.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = JAP
		from = 1372.1.1
		to = 1405.1.1
		monthly_chance = 8
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	trigger = {
		has_ruler = yes
		has_variable = jap_integrating_the_shugo
		has_variable = jap_shukuro_kaigi_expanded_clans
		has_reform = government_reform:shogunate_kanrei_council
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
	}

	option = { # The council has proven to be quite effective.
		name = flavor_jap.115.a
		historical_option = yes
		add_stability = stability_extreme_bonus
		add_legitimacy = legitimacy_severe_bonus
	}
}
```