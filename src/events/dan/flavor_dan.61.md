## flavor_dan.61 传教学院

### 时间范围
- **触发窗口**：1337.1.1 - 1837.1.1
- **触发概率**：每月 1% 概率

### 触发条件
- 国家宗教为 **路德宗**。
- 国内路德宗信徒比例 **大于 10%**。

### 关键效果
**选项 A：flavor_dan.61.a**
- **历史选项**：是
- 获得 **微弱的宗教影响力加成**。
- 解锁政府改革效果：**丹麦传教学院**。
- 社会价值观 **“灵性主义 vs 人文主义”** 小幅向左（灵性主义方向）移动。

**选项 B：flavor_dan.61.b**
- 获得 **微弱的稳定度加成**。
- 社会价值观 **“灵性主义 vs 人文主义”** 小幅向右（人文主义方向）移动。

### 背景介绍
此事件反映了丹麦在宗教改革后，为巩固和传播路德宗信仰而建立专门机构的历史进程。作为北欧路德宗的核心国家，丹麦在确立国教后，面临着在国内进一步推广信仰、巩固宗教统一，并可能对外进行传教的任务。建立“传教学院”是这一政策的具体体现，旨在系统性地管理宗教事务、培训神职人员，并影响社会的主流价值观。事件中的不同选项代表了国家在宗教虔诚与社会稳定、灵性追求与人文关怀之间的不同政策侧重点。

### 完整事件代码
```plaintext
flavor_dan.61 = { #College of Missions
	type = country_event
	title = flavor_dan.61.title
	desc = flavor_dan.61.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = DAN
		from = 1337.1.1
		to = 1837.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		religion = religion:lutheran
		"religion_percentage_in_country(religion:lutheran)" > 0.10
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:burghers_estate }
	}
	option = {
		name = flavor_dan.61.a
		historical_option = yes
		add_religious_influence = religious_influence_weak_bonus
		unlock_government_reform_effect = { type = dan_college_of_missions }
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_left }
	}

	option = {
		name = flavor_dan.61.b
		add_stability = stability_weak_bonus
		change_societal_value = { type = spiritualist_vs_humanist value = societal_value_minor_move_to_right }
	}
}
```