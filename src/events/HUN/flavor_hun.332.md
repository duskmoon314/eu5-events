## flavor_hun.332 第二次维斯格拉德会议

**时间范围**  
无明确时间范围（代码中未定义 `from` 和 `to` 字段）  
**触发概率**  
无明确触发概率（代码中未定义 `monthly_chance` 字段）

**触发条件**  
无明确触发条件（代码中未定义 `trigger` 字段）

**关键效果**  
- **历史选项**（`historical_option = yes`）：
  - 与波兰（`c:POL`）建立“王冠联合协定”（`relation_type:union_of_crowns_pact`）关系。
  - 匈牙利对波兰增加“同意第二次维斯格拉德会议”（`agreed_second_congress_of_visegrad`）好感度修正。
  - 波兰对匈牙利增加“同意第二次维斯格拉德会议”（`agreed_second_congress_of_visegrad`）好感度修正。

**背景介绍**  
该事件模拟了匈牙利与波兰之间通过第二次维斯格拉德会议达成的重要政治协定。维斯格拉德会议是中欧国家间协调外交与王室事务的历史性会晤，第二次会议旨在巩固两国间的王室联合，增强政治互信与合作，共同应对区域挑战。

**完整事件代码**
```pdx
flavor_hun.332 = {
	type = country_event
	title = flavor_hun.332.title
	desc = flavor_hun.332.desc
	illustration_tags = {
        10 = happy
        10 = interior
    }
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}
	option = {
		name = flavor_hun.332.a
		historical_option = yes
		create_relation = {
			first = this
			second = c:POL
			type = relation_type:union_of_crowns_pact
		}
		add_opinion = { target = c:POL modifier = agreed_second_congress_of_visegrad }
		reverse_add_opinion = { target = c:POL modifier = agreed_second_congress_of_visegrad }
	}
}
```