## [flavor_nor.8] 挪威-苏格兰战略联姻

### 时间范围
- **事件窗口**：无明确 `from` 和 `to` 日期限制（代码中未指定，通常为游戏全程可触发）
- **触发概率**：无 `monthly_chance` 字段（通常为条件触发或一次性事件）

### 触发条件
- **主要条件**：代码中未显示 `trigger` 字段，具体触发条件需参考游戏内其他机制或事件链。

### 关键效果
**选项：** `flavor_nor.8.a`（代码中未标注 `historical_option`，但内容具有历史性）
- **财政**：获得 `200.00` 金币。
- **外交**：
  - 苏格兰（`c:SCO`）对挪威（事件触发国）增加“挪威战略联姻”观点修正。
  - 挪威与苏格兰之间建立停战协议。
- **领土变更**：
  - 奥克尼地区（`location:orkney`）所有权转移给苏格兰，并为苏格兰添加核心，同时移除挪威的核心。
  - 设得兰地区（`location:shetland`）所有权转移给苏格兰，并为苏格兰添加核心，同时移除挪威的核心。
- **内政**：挪威贵族阶层（`estate_type:nobles_estate`）满意度小幅下降（`estate_satisfaction_mild_penalty`）。

### 背景介绍
该事件模拟了历史上挪威与苏格兰之间通过联姻解决领土争端的外交安排。1468年，挪威国王克里斯蒂安一世将其女儿玛格丽特嫁给苏格兰国王詹姆斯三世，作为嫁妆的一部分，奥克尼群岛和设得兰群岛被抵押给苏格兰。这一联姻不仅巩固了两国王室关系，也实质性地改变了北海地区的领土控制格局，最终导致这些岛屿永久性地脱离挪威统治。

### 完整事件代码
```pdx
flavor_nor.8 = {
	type = country_event
	title = flavor_nor.8.title
	desc = flavor_nor.8.desc

	illustration_tags = {
        10 = happy
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_nor.8.a
		add_gold = 200.00
		c:SCO = {
			add_opinion = { target = root modifier = nor_strategic_marriage }
			add_truce_with = { target = root }
		}
		location:orkney = {
			change_location_owner = c:SCO
			add_core = c:SCO
			remove_core = c:NOR
		}
		location:shetland = {
			change_location_owner = c:SCO
			add_core = c:SCO
			remove_core = c:NOR
		}
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_mild_penalty }
	}
}
```