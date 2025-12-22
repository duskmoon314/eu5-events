## [flavor_mam.5] 马穆鲁克介入塞浦路斯

**时间范围**  
该事件为动态历史事件，无固定 `from` 和 `to` 日期限制。触发概率由游戏引擎动态计算，代码中未指定 `monthly_chance`。

**触发条件**  
事件代码中未直接定义 `trigger` 字段，其触发条件由游戏引擎在其他逻辑或文件中定义。

**关键效果**  
- **选项 A (flavor_mam.5.a)**：
  - **对塞浦路斯 (CYP) 的效果**：
    - 增加对事件发起国（马穆鲁克，MAM）的 `mam_installed_ruler` 观点修正。
    - 成为事件发起国（马穆鲁克，MAM）的附庸国（`subject_type:vassal`）。
  - **对事件发起国的效果**：
    - 获得巨额威望加成（`prestige_extreme_bonus`）。

**背景介绍**  
此事件描述了马穆鲁克苏丹国（MAM）在地中海东部的政治扩张，特别是对塞浦路斯岛（CYP）的介入。历史上，塞浦路斯因其战略位置和资源，长期成为周边强权（如威尼斯、马穆鲁克、奥斯曼）争夺的对象。马穆鲁克苏丹国可能通过扶植亲马穆鲁克的统治者或直接施加政治压力，试图将塞浦路斯纳入其势力范围，使其成为自己的附庸国，从而增强其在地中海的海上影响力并获取威望。

**完整事件代码**
```plaintext
flavor_mam.5 = {
	type = country_event
	title = flavor_mam.5.title
	desc = flavor_mam.5.desc

	illustration_tags = {
 		10 = happy
 		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_mam.5.a
		c:CYP = {
			add_opinion = { target = root modifier = mam_installed_ruler }
			make_subject_of = {  target = c:MAM type = subject_type:vassal }
		}
		add_prestige = prestige_extreme_bonus
	}
}
```