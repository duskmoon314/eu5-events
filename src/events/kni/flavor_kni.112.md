## [flavor_kni.112] 事件名（标题待本地化）

### 时间范围
- **触发时间窗口**：无明确 `from` 与 `to` 日期限制。
- **触发概率**：无 `monthly_chance` 设定，为一次性事件 (`fire_only_once = yes`)。

### 触发条件
- **事件类型**：国家事件 (`type = country_event`)。
- **唯一性**：仅能触发一次 (`fire_only_once = yes`)。
- **具体触发条件**：代码中未定义 `trigger` 字段，具体触发逻辑需参考游戏内其他设定。

### 关键效果
- **选项名称**：`flavor_kni.112.a`（名称待本地化）。
- **效果**：
  - 国家稳定度遭受轻微惩罚 (`add_stability = stability_mild_penalty`)。

### 背景介绍
此事件涉及国家与神职人员阶层（教士阶层）的互动。从事件插画标签（包含“愤怒”、“室内”）及立即效果（展示教士阶层作为前景与背景）来看，事件可能描绘了国家与教会之间的一次紧张内部会议或冲突。选择唯一的选项将导致国家稳定度轻微下降，暗示了处理与强大宗教势力关系的复杂性及其对国家治理的直接影响。

### 完整事件代码
```pdx
flavor_kni.112 = {
	type = country_event
	title = flavor_kni.112.title
	desc = flavor_kni.112.desc
	fire_only_once = yes

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_kni.112.a

		add_stability = stability_mild_penalty
	}
}
```