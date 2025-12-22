## [flavor_bav.31] 巴伐利亚贵族事件

### 时间范围
- **起始日期**：未指定（无 `from` 字段）
- **结束日期**：未指定（无 `to` 字段）
- **触发概率**：未指定（无 `monthly_chance` 字段）

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **触发条件**：未在代码中明确指定（`trigger` 字段缺失）

### 关键效果
- **选项名称**：`flavor_bav.31.a`
- **效果**：
  - 减少少量威望（`add_prestige = prestige_mild_penalty`）

### 背景介绍
此事件为巴伐利亚专属的动态历史事件，涉及贵族阶层。事件描述（`desc`）和标题（`title`）的具体内容由本地化文件定义，通常与贵族内部事务、权力斗争或政治压力相关。事件发生时，玩家将面临一个选择，该选择会导致国家威望受到轻微负面影响。

### 完整事件代码
```plaintext
flavor_bav.31 = {
    type = country_event
    title = flavor_bav.31.title
    desc = flavor_bav.31.desc

    illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_bav.31.a

		add_prestige = prestige_mild_penalty
	}
}
```