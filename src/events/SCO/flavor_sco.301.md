## flavor_sco.301 内部纷争，宿敌当前

### 时间范围
- **触发窗口**：1542.1.1 - 1572.1.1
- **触发概率**：每月 10% 概率

### 触发条件
事件仅在满足以下所有条件时可能发生：
- 国家拥有君主。
- 政府类型为君主制。
- 名为 `script_john_knox` 的人物存在。
- 加尔文宗宗教已启用。
- 英格兰 (`c:ENG`) 国家存在。
- 未与英格兰处于战争状态。

### 关键效果
事件提供两个选项：

1.  **选项 A：尽管我们内部存在冲突，但我们必须专注于外部敌人**
    - **名称**：`flavor_sco.301.a`
    - **历史选项**：是
    - **效果**：为国家添加名为 `sco_focus_on_exterior_enemies` 的修正，持续 **5** 年（若已有此修正则延长持续时间）。
    - **AI 选择权重**：65%

2.  **选项 B：苏格兰的内部稳定必须是我们的重点**
    - **名称**：`flavor_sco.301.b`
    - **效果**：为国家添加名为 `sco_focus_on_interior` 的修正，持续 **15** 年（若已有此修正则延长持续时间）。
    - **AI 选择权重**：35%

### 背景介绍
16世纪中叶，苏格兰正处于一个关键的十字路口。宗教改革运动在约翰·诺克斯等人的推动下，使国内加尔文宗势力日益壮大，引发了深刻的社会与政治分裂。与此同时，南方的英格兰始终是苏格兰王国的传统威胁与地缘政治对手。此事件反映了苏格兰王室面临的艰难抉择：是优先处理国内因宗教改革引发的动荡与统一问题，还是将国家资源与注意力集中于应对外部，尤其是来自英格兰的长期威胁。

### 事件代码
```txt
flavor_sco.301 = { # Internal Division, Old Enemies
	type = country_event
	fire_only_once = yes
 	title = flavor_sco.301.title
 	desc = flavor_sco.301.desc

	dynamic_historical_event = {
		tag = SCO
		from = 1542.1.1
		to = 1572.1.1
		monthly_chance = 10
	}

 	trigger = {
		has_ruler = yes
		government_type = government_type:monarchy
		exists = character:script_john_knox
		religion:calvinist = { is_religion_enabled = yes }
		country_exists = c:ENG
		NOT = { is_at_war_with = c:ENG }
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
            save_scope_as = sco_ruler
        }
		character:script_john_knox ?= {
			save_scope_as = target_character
		}
	}

 	option = { # Despite our internal conflicts, we must stay focus on our exterior enemies
		name = flavor_sco.301.a
		historical_option = yes
		add_country_modifier = { modifier = sco_focus_on_exterior_enemies years = 5 mode = add_and_extend }
		ai_chance = {
			factor = 0.65
		}
 	}

 	option = { # The internal stability of Scotland must be our focus
		name = flavor_sco.301.b
		add_country_modifier = { modifier = sco_focus_on_interior years = 15 mode = add_and_extend }
		ai_chance = {
			factor = 0.35
		}
 	}
}
```