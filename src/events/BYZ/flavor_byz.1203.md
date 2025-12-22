## [flavor_byz.1203] 拜占庭宫廷事件

### 时间范围
- **触发时间范围**：未指定具体日期（代码中未包含 `from` 和 `to` 字段）
- **触发概率**：未指定每月概率（代码中未包含 `monthly_chance` 字段）

### 触发条件
- **一次性事件**：`fire_only_once = yes`（该事件仅触发一次）
- **隐藏肖像**：`hide_portraits = yes`（事件中不显示人物肖像）
- **国家事件**：`type = country_event`（事件类型为国家事件）
- **插图标签**：包含 `angry`（愤怒）和 `interior`（室内）情绪/场景标签

### 关键效果
**选项 A**
- **名称**：`flavor_byz.1203.a`
- **效果**：`add_prestige = prestige_mild_penalty`（增加轻微声望惩罚）

### 背景介绍
该事件为拜占庭帝国（BYZ）的一个宫廷事件，涉及特定历史人物——拜占庭的狄奥多拉·坎塔库泽娜（Theodora Kantakouzene）和奥斯曼帝国的奥尔汗（Orhan）。事件发生在室内场景，情绪氛围紧张（愤怒），可能反映了拜占庭与奥斯曼帝国之间的政治联姻、宫廷阴谋或外交危机。事件通过声望惩罚体现了决策带来的负面影响。

### 完整事件代码
```pdx
flavor_byz.1203 = { #
	hide_portraits = yes
	type = country_event
	title = flavor_byz.1203.title
	desc = flavor_byz.1203.desc

	fire_only_once = yes
	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		character:byz_theodora_kantakouzene ?= {
			save_scope_as = theodora_scope
		}
		character:tur_orhan ?= {
			save_scope_as = orhan_scope
		}
	}

	option = {
		name = flavor_byz.1203.a
		add_prestige = prestige_mild_penalty
	}
}
```