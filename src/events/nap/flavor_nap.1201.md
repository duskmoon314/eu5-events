## flavor_nap.1201 Robert and Petrarca (Petrarca Moves)

### 时间范围
- **起始日期**：未指定 (`from` 字段缺失)
- **结束日期**：未指定 (`to` 字段缺失)
- **触发概率**：未指定 (`monthly_chance` 字段缺失)

### 触发条件
- **触发条件**：未指定 (`trigger` 字段缺失)

### 关键效果
- **选项 A**：`flavor_nap.1201.a`
  - **历史选项**：是 (`historical_option = yes`)
  - **具体效果**：未指定其他修正项、数值变化或人物操作

### 背景介绍
此事件涉及罗伯特与彼特拉克（彼特拉克的迁移）。从事件标题和ID推断，这可能与文艺复兴时期重要人物、诗人弗朗切斯科·彼特拉克（Francesco Petrarca）的活动或影响有关，彼特拉克是人文主义的关键人物，其作品和思想对欧洲文化发展产生了深远影响。事件可能反映了彼特拉克与某位统治者（如罗伯特）之间的互动，或其迁移对特定地区（如那不勒斯）文化、政治带来的变化。

### 完整事件代码
```plaintext
flavor_nap.1201 = { #Robert and Petrarca (Petrarca Moves)
	type = country_event

	title = flavor_nap.1201.title
	desc = flavor_nap.1201.desc

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate= {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	fire_only_once = yes

	option = {
		name = flavor_nap.1201.a
		historical_option = yes
	}
}
```