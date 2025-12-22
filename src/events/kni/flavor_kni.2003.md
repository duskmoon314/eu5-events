## [flavor_kni.2003] 骑士团内部事件

### 时间范围
- **起始日期**：未指定（`from` 字段缺失）
- **结束日期**：未指定（`to` 字段缺失）
- **触发概率**：未指定（`monthly_chance` 字段缺失）

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **触发条件**：未指定（`trigger` 字段缺失）

### 关键效果
- **选项 A**：
  - **名称**：`flavor_kni.2003.a`
  - **提示**：`flavor_kni.2003.a.t`（自定义提示文本）
  - **历史选项**：未标注（`historical_option = yes` 字段缺失）

### 背景介绍
此事件描述了骑士团（KNI）内部发生的一个特定事件，可能与贵族阶层（Nobles Estate）的情绪或内部事务相关。事件通过插画和视觉效果强调了贵族阶层在事件中的核心地位，但具体的历史背景和细节需结合游戏本地化文本进一步解读。

### 完整事件代码
```plaintext
flavor_kni.2003 = {
	type = country_event
	title = flavor_kni.2003.title
	desc = flavor_kni.2003.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_kni.2003.a
		custom_tooltip = flavor_kni.2003.a.t
	}
}
```