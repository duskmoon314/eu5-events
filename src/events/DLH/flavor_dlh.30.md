## [flavor_dlh.30] 虔诚的统治者

### 时间范围
- **事件窗口**：无特定 `from` 和 `to` 日期限制，可在符合触发条件的任意时间发生。
- **触发概率**：无 `monthly_chance` 字段，触发依赖于条件满足。

### 触发条件
事件仅在满足以下所有条件时可能被触发：
1. 国家的主流宗教属于 **穆斯林宗教组** (`religion.group = religion_group:muslim`)。
2. 当前统治者 (`ruler`) 必须满足：
   - 拥有变量 `dlh_mad_sultan_events`。
   - **不**拥有角色修正 `dlh_piety_focus_ruler`。

### 关键效果
- **选项名称**：`flavor_dlh.30.a`
- **效果**：
  - 对当前统治者或摄政 (`ruler_or_regent`) 添加角色修正 `dlh_piety_focus_ruler`。
  - 该修正的持续时间为 **2年**，采用“添加并延长”模式 (`mode = add_and_extend`)。

### 背景介绍
此事件描绘了一位穆斯林国家的统治者，在特定个人经历（由变量`dlh_mad_sultan_events`暗示）的影响下，决定将个人与国家的重心转向宗教虔诚。面对可能的内外挑战，统治者选择通过深化与宗教阶层（乌莱玛）的联系、强化宗教实践来巩固统治的合法性，并寻求精神层面的指引。这通常意味着在未来一段时间内，国家的政策将更倾向于宗教事务。

### 完整事件代码
```pdx
flavor_dlh.30 = {
	type = country_event
	title = flavor_dlh.30.title
	desc = flavor_dlh.30.desc
	historical_info = flavor_dlh.30.historical_info

	illustration_tags = {
		10 = interior
		10 = regular
	}

	trigger = {
		religion.group = religion_group:muslim
		ruler ?= {
			has_variable = dlh_mad_sultan_events
			NOT = { has_character_modifier = dlh_piety_focus_ruler }
		}	
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= {
			save_scope_as = target_character
		}	
	}

	option = {
		name = flavor_dlh.30.a
		
		ruler_or_regent ?= {
			add_character_modifier = {
				mode = add_and_extend
				modifier = dlh_piety_focus_ruler
				years = 2
			}
		}
	}
}
```