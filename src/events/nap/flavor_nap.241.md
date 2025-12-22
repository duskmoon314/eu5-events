## [flavor_nap.241] 城市之邀

### 时间范围
- **触发时间**：无明确 `from` 与 `to` 日期限制（事件为一次性触发）
- **触发概率**：无 `monthly_chance` 字段（由特定条件或前置事件触发）

### 触发条件
- **主要条件**：事件代码中未直接定义 `trigger` 字段，其触发依赖于游戏内部逻辑或前置事件（如 `fire_only_once = yes` 表示该事件在游戏中仅能发生一次）

### 关键效果
**选项 A：`flavor_nap.241.a`（历史选项）**
- 财政支出：支付相当于 **教皇国（PAP）4个月贸易与税收月收入** 的金额（`multiply = -4`）
- 贵族阶层满意度：获得 **微弱增益**（`estate_satisfaction_weak_bonus`）
- 外交关系：**那不勒斯王国（NAP）** 对本国增加 **支持君主** 好感度（`opinion_supportive_monarch`）
- 后续事件：20天后 **静默触发** 事件 `flavor_nap.242`

**选项 B：`flavor_nap.241.b`**
- 贵族阶层满意度：受到 **微弱惩罚**（`estate_satisfaction_weak_penalty`）
- 外交关系：**那不勒斯王国（NAP）** 对本国增加 **落后君主** 好感度（`opinion_backward_monarch`）
- 后续事件：20天后 **静默触发** 事件 `flavor_nap.243`

### 背景介绍
该事件反映了中世纪晚期教廷与世俗君主之间的复杂互动。1309年，教皇克雷芒五世在法国国王腓力四世的压力下，将教廷从罗马迁至阿维尼翁，开启了“阿维尼翁之囚”时期。事件中，那不勒斯王国可能面临是否资助或支持教廷迁回罗马的抉择，这一决定将直接影响其与教廷的关系、国内贵族阶层的立场，并可能引发后续的政治与宗教连锁反应。

### 完整事件代码
```pdx
flavor_nap.241 = { #An offer for the City
	type = country_event

	title = flavor_nap.241.title
	desc = flavor_nap.241.desc

	fire_only_once = yes

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:rome = { save_scope_as = rome_location }
		location:avignon = { save_scope_as = target_location }
		character:pap_clement_v = {
			save_scope_as = old_pope_scope
		}
	}

	option = {
		name = flavor_nap.241.a
		historical_option = yes
		add_gold = {
			value = c:PAP.monthly_income_trade_and_tax
			multiply = -4
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_bonus }
		c:NAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
			trigger_event_silently = { id = flavor_nap.242  days = 20 }
		}
	}

	option = {
		name = flavor_nap.241.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_weak_penalty }

		c:NAP = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
			trigger_event_silently = { id = flavor_nap.243  days = 20 }
		}
	}
}
```