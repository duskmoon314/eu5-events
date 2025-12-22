## [flavor_fra.520] 独生子诏与詹森主义

### 时间范围
- **事件窗口**：1720.1.1 - 1740.1.1
- **触发概率**：每月 40% 概率

### 触发条件
- 本国必须拥有一位君主。
- 国家 `PAP`（教皇国）必须存在。
- 国家 `PAP`（教皇国）必须拥有一位君主。
- 本国的国教必须是天主教。

### 关键效果
**选项：詹森主义的合法性很快需要被决定**
- **历史选项**：是
- 设置变量 `janseism_conflict_events` 的值为 1。
- 显示自定义提示：`janseism_unigenitus_conflict_events_wilL_occur`。
- 解锁法律：`fra_jansenism_legality`。
- 添加政策：`policy:jansenism_no_formal_law`。
- 为国家添加一个持续 **25年** 的修正：`fra_jansenism_unigenitus_conflict`。

### 背景介绍
该事件反映了18世纪早期法国天主教内部的重大神学与政治冲突。1713年，教皇克莱门特十一世颁布《独生子诏》，谴责了源自科尼利厄斯·詹森著作的詹森主义。詹森主义强调宿命论和严格的道德准则，在法国教会内部拥有大量支持者，尤其是巴黎外方传教会和部分高等法院。法国王室和教廷试图强制推行《独生子诏》，引发了法国国内詹森派（包括许多议会成员和知识分子）的长期抵制，这场冲突深刻影响了法国的宗教格局、王权与教权关系以及社会思潮，为后续的启蒙运动和宗教改革埋下了伏笔。

### 完整事件代码
```txt
flavor_fra.520 = { # The Unigenitus and Jansenism
	type = country_event
	fire_only_once = yes
 	title = flavor_fra.520.title
 	desc = flavor_fra.520.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1720.1.1
		to = 1740.1.1
		monthly_chance = 40
	}

 	trigger = {
		has_ruler = yes
		country_exists = c:PAP
		c:PAP = {
			has_ruler = yes
		}
		religion = religion:catholic
 	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= {
            save_scope_as = fra_ruler
        }
		c:PAP = {
        	ruler ?= {
            	save_scope_as = pap_ruler
        	}
		}
	}

 	option = { # This legality of Jansenism will soon need to be decided
		name = flavor_fra.520.a
		historical_option = yes
		set_variable = { name = janseism_conflict_events value = 1 }
		custom_tooltip = janseism_unigenitus_conflict_events_wilL_occur
		unlock_law_effect = { type = fra_jansenism_legality }
		add_policy = policy:jansenism_no_formal_law
		add_country_modifier = { modifier = fra_jansenism_unigenitus_conflict years = 25 mode = add }
 	}
}
```