## flavor_son.1005 朝觐资金使用

### 时间范围
- **事件周期**：无明确 `from` 和 `to` 日期限制，为动态触发事件
- **触发概率**：无 `monthly_chance` 设置，由游戏机制或前置事件触发

### 触发条件
- 事件无全局 `trigger` 字段，通过前置事件或游戏状态触发
- 各选项有独立触发条件：
  - **选项A**：需满足变量 `hajj_money` ≥ 1000
  - **选项B**：需满足麦加（`location:mecca`）的所有者不是触发国（`root`），且变量 `hajj_money` ≥ 1000
  - **选项C**：需满足变量 `hajj_money` ≥ 1000
  - **选项D**：无触发条件，可直接选择

### 关键效果
#### 选项A（flavor_son.1005.a）
- **触发条件**：`hajj_money` ≥ 1000
- **效果**：
  - 增加少量威望（`prestige_mild_bonus`）
  - 隐藏效果：减少变量 `hajj_money` 1000点
  - 显示提示：消耗1000金币（`add_gold = -1000`）

#### 选项B（flavor_son.1005.b）
- **触发条件**：麦加所有者不是触发国，且 `hajj_money` ≥ 1000
- **效果**：
  - 触发国对麦加所有者获得“朝觐外交”好感修正（`opinion_diplomatic_hajj`）
  - 麦加所有者对触发国获得“朝觐外交”好感修正
  - 增加2名外交官（`add_diplomats = 2`）
  - 隐藏效果：减少变量 `hajj_money` 500点
  - 显示提示：消耗500金币（`add_gold = -500`）

#### 选项C（flavor_son.1005.c）
- **触发条件**：`hajj_money` ≥ 1000
- **效果**：
  - 社会价值观向“神秘主义 vs 法学”的右侧轻微移动（`societal_value_tiny_move_to_right`）
  - 隐藏效果：减少变量 `hajj_money` 1000点
  - 显示提示：消耗1000金币（`add_gold = -1000`）

#### 选项D（flavor_son.1005.d）
- **触发条件**：无
- **效果**：
  - 社会价值观向“神秘主义 vs 法学”的右侧轻微移动（`societal_value_tiny_move_to_right`）

### 后续事件
- 事件结束后15天，自动静默触发事件 `flavor_son.1006`

### 背景介绍
该事件模拟了伊斯兰国家在积累朝觐资金（`hajj_money`）后，对这笔宗教资金的不同使用方式。玩家可选择将资金用于提升国家威望、通过朝觐外交改善与麦加控制国的关系并增强外交能力、资助宗教研究以影响社会价值观走向，或在不消耗资金的情况下直接推动宗教思想发展。事件反映了历史上伊斯兰政权对朝觐事务的经济与政治考量。

### 完整事件代码
```plaintext
flavor_son.1005 = {
	type = country_event
	title = flavor_son.1005.title
	desc = flavor_son.1005.desc

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_son.1005.a

		trigger = {
			var:hajj_money >= 1000
		}

		add_prestige = prestige_mild_bonus

		hidden_effect = {
			change_variable = { name = hajj_money subtract = 1000 }
		}

		custom_tooltip = son_show_hajj_money_tt

		show_as_tooltip = {
			add_gold = -1000
		}
	}

	option = {
		name = flavor_son.1005.b

		trigger = {
			location:mecca.owner != root
			var:hajj_money >= 1000
		}

		add_opinion = {
			modifier = opinion_diplomatic_hajj
			target = location:mecca.owner
		}

		location:mecca.owner = {
			add_opinion = {
				modifier = opinion_diplomatic_hajj
				target = root
			}
		}

		add_diplomats = 2

		hidden_effect = {
			change_variable = { name = hajj_money subtract = 500 }
		}

		custom_tooltip = son_show_hajj_money_tt

		show_as_tooltip = {
			add_gold = -500
		}
	}

	option = {
		name = flavor_son.1005.c

		trigger = {
			var:hajj_money >= 1000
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
		name = flavor_son.1005.d

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
	}

	after = {
		trigger_event_silently = { id = flavor_son.1006 days = 15 }
	}
}
```