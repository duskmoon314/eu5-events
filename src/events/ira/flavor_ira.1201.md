## 1201 乌理玛的实用主义

**时间范围**：无指定（事件未定义 `from` 和 `to` 字段，通常由游戏逻辑或前置条件控制触发时机）
**触发概率**：无指定（事件未定义 `monthly_chance` 字段，通常为一次性触发或由特定条件触发）

**触发条件**：
- 此事件代码中未直接定义 `trigger` 字段。在游戏中，其触发通常依赖于外部脚本或前置事件。

**关键效果**：
- **选项 A**：`flavor_ira.1201.a`
  - 为国家添加修正 `ira_pragmatic_ulema`，持续时间为 `modifier_duration_years_normal`（通常为10年），模式为叠加并延长。
- **选项 B**：`flavor_ira.1201.b`
  - 为国家添加修正 `ira_conversion_of_the_clergy`，持续时间为 `modifier_duration_years_short`（通常为5年），模式为叠加并延长。

**背景介绍**：
此事件涉及奥斯曼帝国（或其伊斯兰教地区）的宗教阶层——乌理玛。它代表了统治者在处理宗教事务时面临的选择：是采取更务实、灵活的策略以整合宗教力量服务于国家（选项A），还是推行更激进的改革以转化或控制宗教阶层（选项B）。这反映了历史上伊斯兰帝国中央政权与宗教机构之间复杂的权力互动关系。

**完整事件代码**：
```plaintext
flavor_ira.1201 = {
	type = country_event
	title = flavor_ira.1201.title
	desc = flavor_ira.1201.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	option = {
		name = flavor_ira.1201.a
		add_country_modifier = { modifier = ira_pragmatic_ulema years = modifier_duration_years_normal mode = add_and_extend }
	}
	option = {
		name = flavor_ira.1201.b
		add_country_modifier = { modifier = ira_conversion_of_the_clergy years = modifier_duration_years_short mode = add_and_extend }
	}
}
```