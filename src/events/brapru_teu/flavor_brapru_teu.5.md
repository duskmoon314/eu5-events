## [flavor_brapru_teu.5] 条顿骑士团拒绝出售土地

**时间范围**  
事件未定义 `from` 和 `to` 日期，也未定义 `monthly_chance` 概率。该事件通常由特定条件触发。

**触发条件**  
事件代码中未直接定义 `trigger` 字段。触发条件需在游戏的其他脚本或机制中定义。

**关键效果**  
- **选项 A** (`flavor_brapru_teu.5.a`)：
  - 减少少量威望 (`add_prestige = prestige_weak_penalty`)。
  - 与目标国家 `scope:teu_rejecting_tag` 互相添加“TEU_rejected_sale”意见修正 (`add_opinion_mutual_effect`)。

**背景介绍**  
该事件描述了条顿骑士团（或其相关实体）拒绝出售其土地或资产的情景。这一决定可能源于骑士团内部对土地的战略价值、经济考量或政治立场的坚持，但也因此导致其威望受损，并与潜在的购买方（或相关国家）关系恶化。

**完整事件代码**
```plaintext
flavor_brapru_teu.5 = {
	type = country_event
	title = flavor_brapru_teu.5.title
	desc = flavor_brapru_teu.5.desc

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_brapru_teu.5.a

		add_prestige = prestige_weak_penalty
		
		add_opinion_mutual_effect = {
			target = scope:teu_rejecting_tag
			modifier = TEU_rejected_sale
		}
	}
}
```