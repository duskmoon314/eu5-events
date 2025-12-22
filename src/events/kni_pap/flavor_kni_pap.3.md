## flavor_kni_pap.3 骑士团与教廷的互动

### 时间范围
此事件为动态历史事件，无固定的 `from` 和 `to` 日期限制。其触发概率由游戏引擎动态计算，代码中未指定 `monthly_chance`。

### 触发条件
此事件由游戏引擎根据特定条件动态触发。代码中未直接定义 `trigger` 字段，其具体触发逻辑依赖于游戏内部机制。

### 关键效果
- **选项名称**：`flavor_kni_pap.3.a`
- **效果**：
  1.  增加宗教影响力（如果有效）：`20` 点。
  2.  增加威望：`prestige_mild_bonus`（轻度增益）。
  3.  增加陆军传统：`army_tradition_mild_bonus`（轻度增益）。

### 背景介绍
此事件描述了军事修会（如医院骑士团、条顿骑士团）与罗马教廷之间的一次典型互动。作为直属教皇的武装力量，骑士团在宗教、军事和政治上都需要与教廷保持紧密联系。此类互动可能涉及宣誓效忠、请求宗教认可、汇报军事行动或争取支持，其结果通常会巩固骑士团的宗教合法性，提升其在基督教世界的声望和军事荣誉。

### 完整事件代码
```pdx
flavor_kni_pap.3 = {
	type = country_event
	title = flavor_kni_pap.3.title
	desc = flavor_kni_pap.3.desc
	historical_info = flavor_kni_pap.3.historical_info

	illustration_tags = {
        10 = armed
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_kni_pap.3.a
		
		add_religious_influence_if_valid = {
			VALUE = 20
		}

		add_prestige = prestige_mild_bonus

		add_army_tradition = army_tradition_mild_bonus
	}
}
```