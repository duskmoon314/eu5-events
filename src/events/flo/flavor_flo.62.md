## [flavor_flo.62] 美第奇家族的崛起

### 时间范围
**1430.1.1 - 1500.1.1**
- **触发概率**：每月 5% 概率

### 触发条件
- 全局变量 `medici_tag` 所代表的国家必须存在。

### 关键效果
**选项 A：`flavor_flo.62.a`**
- **历史选项**：是
- 核心效果：
  1.  将全局变量 `medici_tag` 国家的统治者设置为当前国家的统治者。
  2.  国家稳定性遭受严重惩罚。
  3.  使全局变量 `medici_tag` 所代表的国家成为当前国家的附庸，附庸类型为 `state_bank`（国家银行）。
  4.  **条件效果**：如果当前国家拥有变量 `stronger_medici`，则新统治者的行政、外交、军事能力各增加10点。

**选项 B：`flavor_flo.62.b`**
- 核心效果：
  1.  国家获得大量的共和传统加成。

**事件后置效果**
- 移除当前国家拥有的变量 `stronger_medici`。

### 背景介绍
此事件模拟了15世纪意大利佛罗伦萨（或托斯卡纳）地区美第奇家族势力崛起并深刻影响当地政治格局的历史进程。美第奇家族凭借其庞大的银行业财富，逐渐从幕后操控走向台前统治，最终确立了家族对佛罗伦萨共和国的实际控制。事件反映了中世纪晚期商业资本与政治权力结合，以及共和体制向寡头或家族统治转变的典型模式。

### 完整事件代码
```eu5
flavor_flo.62 = {
	type = country_event
	title = flavor_flo.62.title
	desc = flavor_flo.62.desc
	historical_info = flavor_flo.62.historical_info
	fire_only_once = yes

	trigger = {
		exists = global_var:medici_tag
	}

	dynamic_historical_event = {
		tag = FLO
		tag = TUS
		from = 1430.1.1
		to = 1500.1.1
		monthly_chance = 5
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }
		global_var:medici_tag = {
			save_scope_as = target_country
			ruler = {
				save_scope_as = target_character
			}
		}
	}

	option = {
		name = flavor_flo.62.a

		historical_option = yes

		set_new_ruler = scope:target_character
		add_stability = stability_severe_penalty

		global_var:medici_tag = {
			make_subject_of = {
				target = ROOT
				type = subject_type:state_bank
			}
		}
		if = {
			limit = {
				has_variable = stronger_medici
			}
			scope:target_character = {
				add_dip = 10
				add_mil = 10
				add_adm = 10
			}
		}
	}

	option = {
		name = flavor_flo.62.b

		add_republican_tradition = republican_tradition_severe_bonus
	}
	after = {
		remove_variable = stronger_medici
	}
}
```