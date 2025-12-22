## [flavor_brapru.1901] 强盗贵族活动

### 时间范围
- **起始日期**：无明确限制（由 `trigger` 条件动态决定）
- **结束日期**：无明确限制（由 `trigger` 条件动态决定）
- **触发概率**：无 `monthly_chance` 字段，事件触发依赖于条件满足，非周期性概率触发

### 触发条件
- 国家必须拥有变量 `PRU_robber_barons_active`
- 国家至少拥有一个省份满足条件 `can_have_robber_barons = yes`

### 关键效果
- **选项名称**：`flavor_brapru.1901.a`
- **效果**：
  - 在选定的“强盗贵族省份”（`scope:robber_baron_province`）上设置 `set_robber_baron_troubles = yes`

### 背景介绍
该事件反映了普鲁士（或相关国家）在特定历史时期面临的“强盗贵族”问题。强盗贵族通常指地方贵族或军事首领滥用权力，在地方上实施掠夺、勒索或非法统治，削弱中央权威并扰乱地方秩序。当国家存在支持此类活动的条件（如特定省份可滋生强盗贵族）且相关变量已激活时，此事件可能被触发，代表中央政府不得不面对并处理这一地方治安与统治危机。

### 完整事件代码
```plaintext
flavor_brapru.1901  = {
	type = country_event
	title = flavor_brapru.1901.title
	desc = flavor_brapru.1901.desc

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	trigger = {
		has_variable = PRU_robber_barons_active
		any_province = {
			can_have_robber_barons = yes
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		select_baron_province = yes
	}

	option = {
		name = flavor_brapru.1901.a

		scope:robber_baron_province = {
			set_robber_baron_troubles = yes
		}
	}
}
```