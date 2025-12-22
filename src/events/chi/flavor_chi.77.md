## [flavor_chi.77] 编纂《四库全书》

### 时间范围
- 事件无明确 `from` 和 `to` 日期限制。
- 触发概率：无 `monthly_chance` 字段，触发依赖于其他条件。

### 触发条件
- 事件代码中未直接提供 `trigger` 字段内容。触发条件需参考游戏内其他相关设置或前置事件。

### 关键效果
**选项：flavor_chi.77.a**
- 移除国家修正：`chi_compiling_grand_encyclopedia`
- 添加国家修正：`chi_grand_encyclopedia`
  - 模式：`add_and_extend`（添加并延长持续时间）
  - 持续时间：`years = -1`（通常表示永久或基于基础持续时间）

### 背景介绍
该事件涉及清代乾隆时期的一项重大文化工程——《四库全书》的编纂。作为中国历史上规模最大的丛书编纂项目，它旨在系统整理、校勘和收录历代典籍，体现了当时朝廷对文化传承与控制的重视。事件反映了国家在文化积累、学术导向以及资源调配方面的决策与影响。

### 完整事件代码
```plaintext
flavor_chi.77 = {
	type = country_event
	title = flavor_chi.77.title
	desc = flavor_chi.77.desc

	illustration_tags = {
		10 = happy
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_chi.77.a

		remove_country_modifier = chi_compiling_grand_encyclopedia

		add_country_modifier = {
			mode = add_and_extend
			modifier = chi_grand_encyclopedia
			years = -1
		}
	}
}
```