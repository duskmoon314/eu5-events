## flavor_hun.170 匈牙利外交政策转向

### 时间范围
**1490.1.1 - 1520.1.1**（每月 5% 概率触发）

### 触发条件
- 国家 `c:HAB`（哈布斯堡君主国）存在。

### 关键效果
**选项：** `flavor_hun.170.a`
- 获得巨量政府力量加成（`government_power_extreme_bonus`）。
- 国家 `c:HAB` 对事件国家（匈牙利）获得观点修正 `hun_bakocz_foreign_policy`。
- 事件国家（匈牙利）对国家 `c:HAB` 获得观点修正 `hun_bakocz_foreign_policy`。

### 背景介绍
该事件模拟了1490年至1520年间，匈牙利王国在特定历史节点下，可能因外部局势（尤其是哈布斯堡势力的存在）而调整其外交政策方向。事件聚焦于匈牙利与哈布斯堡王朝之间关系的潜在转变，反映了这一时期中欧地缘政治的动态变化。

### 完整事件代码
```pdx
flavor_hun.170 = {
	type = country_event
	title = flavor_hun.170.title
	desc = flavor_hun.170.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = HUN
		from = 1490.1.1
		to = 1520.1.1
		monthly_chance = 5
	}

	trigger = {
		country_exists = c:HAB
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_hun.170.a
		add_government_power = government_power_extreme_bonus
		c:HAB = { add_opinion = { target = root modifier = hun_bakocz_foreign_policy }	}
		add_opinion = { target = c:HAB modifier = hun_bakocz_foreign_policy }
	}
}
```