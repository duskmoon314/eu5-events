## flavor_son.1002 朝觐资金的使用

### 时间范围
- 事件未指定 `from` 和 `to` 日期，因此无固定时间范围。
- 事件未指定 `monthly_chance`，因此无固定月度触发概率。

### 触发条件
- 事件代码中未包含 `trigger` 字段，因此该事件可能由其他事件或机制（如 `flavor_son.1001`）触发。

### 关键效果
事件提供两个选项：

**选项 A：flavor_son.1002.a**
- **触发条件**：变量 `hajj_money` 的值大于等于 1000。
- **效果**：
  - 增加少量威望 (`add_prestige = prestige_mild_bonus`)。
  - 对目标地点 (`scope:target_location`)：
    - 少量增加发展度 (`change_development = development_mild_bonus`)。
    - 少量增加繁荣度 (`change_prosperity = prosperity_mild_bonus`)。
  - 社会价值观向“法学”方向轻微移动 (`change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }`)。
  - **隐藏效果**：将变量 `hajj_money` 减少 1000 (`change_variable = { name = hajj_money subtract = 1000 }`)。
  - **工具提示**：显示消耗 1000 金币 (`add_gold = -1000`)。

**选项 B：flavor_son.1002.b**
- **效果**：
  - 无直接数值效果。
  - **工具提示**：显示继续朝觐的提示 (`custom_tooltip = son_continue_hajj_tt`)。

**后续事件**
- 无论选择哪个选项，15天后都将静默触发事件 `flavor_son.1003` (`trigger_event_silently = { id = flavor_son.1003 days = 15 }`)。

### 背景介绍
此事件模拟了伊斯兰国家在积累朝觐资金后所面临的选择。统治者可以选择将资金用于国内建设，以提升特定地区的繁荣与发展，并增强国家威望，同时社会风气可能更倾向于务实法学；或者选择继续为朝觐储蓄资金。这反映了历史上伊斯兰政权如何在宗教义务与国家发展之间进行权衡。

### 完整事件代码
```plaintext
flavor_son.1002 = {
	type = country_event
	title = flavor_son.1002.title
	desc = flavor_son.1002.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_son.1002.a

		trigger = {
			var:hajj_money >= 1000
		}

		add_prestige = prestige_mild_bonus

		scope:target_location = {
			change_development = development_mild_bonus
			change_prosperity = prosperity_mild_bonus
		}

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }

		hidden_effect = {
			change_variable = { name = hajj_money subtract = 1000 }
		}

		custom_tooltip = son_show_hajj_money_tt

		show_as_tooltip = {
			add_gold = -1000
		}
	}

	option = {
		name = flavor_son.1002.b

		custom_tooltip = son_continue_hajj_tt
	}

	after = {
		trigger_event_silently = { id = flavor_son.1003 days = 15 }
	}
}
```