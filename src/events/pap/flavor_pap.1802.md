## flavor_pap.1802 奥斯曼拒绝皈依

**时间范围**  
事件为动态历史事件，无固定 `from` 和 `to` 日期，触发概率取决于游戏内条件，代码中未指定 `monthly_chance`。

**触发条件**  
代码中未直接定义 `trigger` 字段，具体触发条件需参考游戏内其他关联机制或事件链。

**关键效果**  
- **选项 A**（名称对应本地化键 `flavor_pap.1802.a`）：
  - 效果：国家威望遭受严重惩罚（`add_prestige = prestige_severe_penalty`）

**背景介绍**  
该事件描述了奥斯曼帝国在面对外部宗教皈依要求或压力时，选择坚定拒绝并维持自身信仰立场的场景。作为当时横跨欧亚的伊斯兰强权，奥斯曼帝国在宗教、政治与军事上常与基督教世界（尤其是教宗国）发生冲突，拒绝皈依体现了其维护自身宗教权威与帝国认同的立场，但这一决定也可能带来国际声望上的损失。

**完整事件代码**
```txt
flavor_pap.1802 = { #Ottomans Reject the Conversion
	type = country_event
	title = flavor_pap.1802.title
	desc = flavor_pap.1802.desc

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	
	option = {
		name = flavor_pap.1802.a
		add_prestige = prestige_severe_penalty
	}
}
```