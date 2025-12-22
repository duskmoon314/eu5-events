## [flavor_ser.200] 维丹节（Vidovdan）

### 时间范围
- **起始日期**：1340年1月1日
- **结束日期**：1500年1月1日
- **触发概率**：每月 1% 概率

### 触发条件
- 国家必须拥有变量 `vidovdan_variable`

### 关键效果
- **选项 A**（`flavor_ser.200.a`）：
  - 增加少量稳定度（`stability_mild_bonus`）
  - 增加神职人员阶层少量满意度（`estate_satisfaction_mild_bonus`）
- **选项 B**（`flavor_ser.200.b`）：
  - 增加少量威望（`prestige_mild_bonus`）

### 背景介绍
维丹节（Vidovdan）是塞尔维亚东正教的重要宗教节日，纪念圣维塔斯（Saint Vitus）。该节日在塞尔维亚历史上具有深厚的文化和宗教意义，尤其在塞尔维亚帝国时期（如尼曼雅王朝）被广泛庆祝。维丹节后来也与1389年科索沃战役的纪念日相关联，成为塞尔维亚民族认同和宗教传统的重要象征。此事件反映了节日对国家稳定、宗教阶层凝聚力及国家威望的影响。

### 完整事件代码
```plaintext
flavor_ser.200 = { #Vidovdan
	type = country_event
	title = flavor_ser.200.title
	desc = flavor_ser.200.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SER
		from = 1340.1.1
		to = 1500.1.1
		monthly_chance = 1
	}

	trigger = {
		has_variable = vidovdan_variable
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_ser.200.a
		add_stability = stability_mild_bonus
		add_estate_satisfaction = {
			type = estate_type:clergy_estate
			value = estate_satisfaction_mild_bonus
		}
	}

	option = {
		name = flavor_ser.200.b
		add_prestige = prestige_mild_bonus
	}
}
```