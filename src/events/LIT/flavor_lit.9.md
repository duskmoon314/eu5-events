## [flavor_lit.9] 立陶宛宗教冲突

**时间范围**  
该事件为动态历史事件，无具体起止日期（`from` 和 `to` 未定义），触发概率未指定（`monthly_chance` 未定义）。

**触发条件**  
事件代码中未明确列出 `trigger` 字段，因此触发条件需参考游戏内其他相关设置或默认机制。

**关键效果**  
- **选项 A**（名称：`flavor_lit.9.a`）  
  向国家 `LIT`（立陶宛）添加一个“十字军”（`casus_belli:cb_crusade`）的宣战理由。

**背景介绍**  
该事件反映了中世纪至近代早期立陶宛地区可能面临的宗教紧张局势。作为欧洲最后一个皈依基督教的国家，立陶宛在基督教化过程中与周边天主教势力（如条顿骑士团）存在长期冲突。此事件模拟了外部宗教势力对立陶宛施加压力，可能以“十字军”名义对其发动战争的历史背景。

**完整事件代码**  
```plaintext
flavor_lit.9 = {
	type = country_event

	title = flavor_lit.9.title
	desc = flavor_lit.9.desc

	illustration_tags = {
        10 = angry
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_lit.9.a

		add_casus_belli = {
			target = c:LIT
			type = casus_belli:cb_crusade
		}
	}
}
```