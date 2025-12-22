## flavor_plc.2003 利沃尼亚战争宣战理由

### 时间范围
此事件为动态历史事件，无固定的 `from` 和 `to` 日期范围。触发概率取决于游戏状态，无 `monthly_chance` 字段。

### 触发条件
- **主要触发条件 (`major_trigger`)**：国家是利沃尼亚或与之相关的国家 (`is_livonian_or_associated = yes`)。

### 关键效果
**选项：`flavor_plc.2003.a`**
- 获得针对 `scope:livonian_scope` 目标的宣战理由，类型为 `casus_belli:cb_livonian_wars`（利沃尼亚战争）。
- 获得少量外交官加成 (`add_diplomats = diplomats_weak_bonus`)。

### 背景介绍
该事件模拟了波兰-立陶宛联邦（或相关国家）在利沃尼亚地区（今爱沙尼亚和拉脱维亚大部）的利益冲突。历史上，该地区在16世纪成为瑞典、丹麦、波兰-立陶宛联邦和俄罗斯争夺的焦点，引发了长期的利沃尼亚战争。此事件为玩家国家提供了一个针对利沃尼亚相关目标的正式宣战理由，以介入该地区的纷争。

### 完整事件代码
```plaintext
flavor_plc.2003 = {
	type = country_event
	title = flavor_plc.2003.title
	desc = flavor_plc.2003.desc
	historical_info = flavor_plc.2003.historical_info

	major =  yes
	major_trigger = {
		is_livonian_or_associated = yes
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_plc.2003.a

		add_casus_belli = {
			target = scope:livonian_scope
			type = casus_belli:cb_livonian_wars
		}

		add_diplomats = diplomats_weak_bonus
	}
}
```