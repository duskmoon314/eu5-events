## flavor_bav.32 巴伐利亚贵族事件

**时间范围**  
事件无明确 `from` 和 `to` 日期限制，触发概率未指定（`monthly_chance` 未定义）。

**触发条件**  
事件代码中未定义 `trigger` 字段，具体触发条件需参考游戏内其他机制或事件链。

**关键效果**  
- **选项 A**（`flavor_bav.32.a`）：  
  选择此选项将施加 **威望终极惩罚**（`add_prestige = prestige_ultimate_penalty`）。  
  （注：无 `historical_option = yes` 标记，非历史选项）

**背景介绍**  
该事件涉及巴伐利亚贵族阶层内部事务，具体背景未在代码中详细说明。从事件插画标签（`angry`、`interior`）及贵族阶层效果插图来看，可能反映了贵族内部的不满情绪或权力冲突，导致国家威望受到严重打击。

**完整事件代码**
```plaintext
flavor_bav.32 = {
    type = country_event
    title = flavor_bav.32.title
    desc = flavor_bav.32.desc

    illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_bav.32.a

		add_prestige = prestige_ultimate_penalty
	}
}
```