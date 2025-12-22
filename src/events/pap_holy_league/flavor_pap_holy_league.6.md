## [flavor_pap_holy_league.6] 神圣同盟战败

### 时间范围
- **起始日期**：无明确限制（无 `from` 字段）
- **结束日期**：无明确限制（无 `to` 字段）
- **触发概率**：无明确 `monthly_chance` 字段，事件为条件触发型

### 触发条件
- **文件来源**：temp/pap_holy_league/flavor_pap_holy_league.6.txt
- **具体条件**：代码中未包含 `trigger` 字段，触发条件需参考游戏内其他相关机制或事件链。

### 关键效果
- **选项名称**：`flavor_pap_holy_league.6.a`
- **效果**：
  - 严重损失威望（`add_prestige = prestige_severe_penalty`）
  - 严重损失陆军传统（`add_army_tradition = army_tradition_severe_penalty`）
- **历史选项**：未标注 `historical_option = yes`

### 背景介绍
该事件描述了神圣同盟在军事或政治上的重大失败。神圣同盟通常指由教皇国主导、多个天主教国家组成的联盟，旨在对抗共同的威胁（如奥斯曼帝国或新教势力）。事件“神圣同盟战败”意味着联盟在关键冲突中遭受挫败，导致主导国（尤其是教皇国）威望受损，军事声誉下降，可能影响其在天主教世界中的领导地位及后续外交、军事行动。

### 完整事件代码
```txt
flavor_pap_holy_league.6 = { #Holy League Defeated
	type = country_event
	title = flavor_pap_holy_league.6.title
	desc = flavor_pap_holy_league.6.desc
	
	historical_info = flavor_pap_holy_league.6.historical_info

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_pap_holy_league.6.a
		add_prestige = prestige_severe_penalty
		add_army_tradition = army_tradition_severe_penalty
	}
}
```