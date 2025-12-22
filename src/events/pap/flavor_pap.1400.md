## flavor_pap.1400 耶稣会成立

### 时间范围
- **起始日期**：1535.1.1
- **结束日期**：1800.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- 国家宗教为天主教（`religion = religion:catholic`）

### 关键效果
- **选项名称**：`flavor_pap.1400.a`
- **历史选项**：是（`dynamic_historical_event` 标记）
- **核心效果**：
  1. 为国际组织“天主教会”设置变量 `society_of_jesus_founded`。
  2. 为国际组织“天主教会”添加政策 `policy:society_of_jesus_allowed`。
  3. 所有宗教为天主教的国家将静默触发事件 `flavor_pap.1401`。

### 背景介绍
该事件模拟了耶稣会（Society of Jesus）在历史上的成立过程。耶稣会由依纳爵·罗耀拉于1540年创立，是天主教修会之一，在反宗教改革时期发挥了重要作用，致力于教育、传教和学术研究。游戏中，此事件标志着天主教会内部的一个重要组织发展，允许相关政策和后续事件在符合条件的国家中展开。

### 完整事件代码
```plaintext
flavor_pap.1400 = {
	type = country_event
	title = flavor_pap.1400.title
	desc = flavor_pap.1400.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = PAP
		from = 1535.1.1
		to = 1800.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}
	
	trigger = {
		religion = religion:catholic
	}
	option = {
		name = flavor_pap.1400.a
		custom_tooltip = flavor_pap.1400.tooltip
		international_organization:catholic_church = {
			set_variable = society_of_jesus_founded
		}
		international_organization:catholic_church = {
			add_policy_to_international_organization = policy:society_of_jesus_allowed
		}
		every_country = {
			limit = {
				religion = religion:catholic
			}
			trigger_event_silently = { id = flavor_pap.1401 }
		}
	}
}
```