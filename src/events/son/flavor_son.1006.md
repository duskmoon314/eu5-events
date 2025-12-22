## [flavor_son.1006] 朝觐资金处理

### 时间范围
此事件为动态历史事件，无固定的 `from` 和 `to` 日期限制。其触发由游戏逻辑控制，无 `monthly_chance` 概率设定。

### 触发条件
此事件代码中未包含 `trigger` 字段，其触发机制依赖于外部脚本或前置事件。

### 关键效果
事件提供一个选项：
- **选项 A** (`flavor_son.1006.a`)：
  - **效果**：将国家变量 `hajj_money` 中存储的所有剩余黄金归还至国库。
  - **隐藏效果**：执行后，移除国家变量 `hajj_money`。

### 背景介绍
此事件处理与“朝觐”（Hajj）相关的财政事务。在游戏中，国家可能为资助穆斯林信徒前往麦加朝圣而设立专项基金。本事件标志着朝觐周期的结束或相关项目的终止，将此前积累的专项资金结算并收归国库。

### 完整事件代码
```plaintext
flavor_son.1006 = {
	type = country_event
	title = flavor_son.1006.title
	desc = flavor_son.1006.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_son.1006.a

		custom_tooltip = son_all_remaining_gold_will_return_to_treasury_tt
		add_gold = var:hajj_money

		hidden_effect = {
			remove_variable = hajj_money
		}
	}
}
```