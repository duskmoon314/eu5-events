## [flavor_cas.1402] 对敌对宣称的反应

**时间范围**  
事件为动态历史事件，无固定 `from` 和 `to` 日期限制，触发概率由游戏动态计算（未指定 `monthly_chance`）。

**触发条件**  
事件代码中未明确列出 `trigger` 字段，具体触发条件需参考游戏内其他相关设置。

**关键效果**  
- **选项**：`flavor_cas.1402.a`  
  - 对目标 `scope:italian_rival` 添加观点修正 `claimed_italy`（未标注为历史选项）

**背景介绍**  
该事件反映了在意大利战争背景下，国家对敌对势力在意大利地区提出领土宣称的即时反应。通过外交手段表达立场，可能影响两国关系，体现了这一时期欧洲各国对意大利半岛控制权的激烈争夺。

**完整事件代码**  
```plaintext
flavor_cas.1402 = { #Reaction to rival claims
	type = country_event
	title = flavor_cas.1402.title
	desc = flavor_cas.1402.desc
	image = "gfx/interface/illustrations/situation/italian_wars.dds"

	option = {
		name = flavor_cas.1402.a

		add_opinion = {
			target = scope:italian_rival
			modifier = claimed_italy
		}
	}
}
```