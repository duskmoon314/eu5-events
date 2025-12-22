## [flavor_teu.302] 格伦瓦德之剑

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件触发概率未指定（`monthly_chance` 未定义）。

**触发条件**  
事件代码中未定义 `trigger` 字段，因此无具体触发条件。

**关键效果**  
- **选项 A**（`flavor_teu.302.a`）：
  - 在首都创建一件艺术品：
    - 类型：王权标志（`work_of_art_type:regalia`）
    - 关键标识：`TEU_swords_of_grunwald`
    - 品质：85 至 95 之间随机

**背景介绍**  
该事件围绕“格伦瓦德之剑”这一象征王权或历史遗产的艺术品展开。格伦瓦德之战（1410年）是条顿骑士团与波兰-立陶宛联军的关键战役，此剑可能代表战役的胜利遗产或骑士团权威的象征。事件通过创建高品质的王权标志物，强化国家或统治者的正统性与历史传承。

**完整事件代码**
```plaintext
flavor_teu.302 = {
	type = country_event
	title = flavor_teu.302.title
	desc = flavor_teu.302.desc

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_teu.302.a

		capital = {
			create_art = {
				quality = { 85 95 }
				type = work_of_art_type:regalia
				key = TEU_swords_of_grunwald
			}
		}
	}
}
```