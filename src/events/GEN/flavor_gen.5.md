## [flavor_gen.5] 拒绝贸易请求

### 时间范围
此事件为动态历史事件，无固定的 `from` 和 `to` 日期限制。其触发概率由游戏引擎根据 `monthly_chance` 机制动态决定，具体概率未在代码中明确定义。

### 触发条件
此事件代码未包含 `trigger` 字段，其触发条件由游戏引擎在特定情境下（可能与市民阶层互动相关）自动判定。

### 关键效果
- **选项：`flavor_gen.5.a`**
  - **历史选项：** 否（代码中未标记 `historical_option = yes`）
  - **核心结果：**
    1.  **对奥斯曼的外交影响：** 国家 `TUR`（奥斯曼帝国）将对我国（事件触发国）添加一个名为 `gen_trade_access_denied` 的意见修正（具体数值由游戏定义）。
    2.  **国家威望损失：** 我国将遭受一次 `prestige_mild_penalty`（轻微威望惩罚）。

### 背景介绍
此事件描述了一个国家拒绝了来自其市民阶层（Burghers Estate）的某项贸易相关提议或请求。作为回应，市民阶层表达了不满（通过插画情绪标签体现）。这一决定不仅可能在国内引发阶层矛盾，还可能因为影响了潜在的贸易利益或协议，而招致重要贸易伙伴——奥斯曼帝国的外交反感。

### 完整事件代码
```plaintext
flavor_gen.5 = {
	type = country_event
	title = flavor_gen.5.title
	desc = flavor_gen.5.desc
	illustration_tags = {
		10 = angry
		10 = interior
	}
	immediate = { 
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}
	option = {
		name = flavor_gen.5.a
		c:TUR = {
			add_opinion = { target = root modifier = gen_trade_access_denied }
		}
		add_prestige = prestige_mild_penalty
	}
}
```