## flavor_ven.9 圣安德烈亚堡垒的建造

### 时间范围
**1545.1.1 - 1600.1.1**
- 在此时间范围内，每月有 **10%** 的概率触发此事件。

### 触发条件
- 国家 **必须拥有** 威尼斯（Venice）地区。

### 关键效果
**选项 A：`flavor_ven.9.a`**
- **历史选项**：是
- 在威尼斯（Venice）地区 **建造** 建筑：`building_type:fortezza_di_sant_andrea`（圣安德烈亚堡垒）。

**选项 B：`flavor_ven.9.b`**
- 获得 **少量威望惩罚**（`prestige_weak_penalty`）。

### 背景介绍
此事件反映了16世纪中后期威尼斯共和国为加强其核心领土——威尼斯城的防御而进行的军事建设。圣安德烈亚堡垒（Fortezza di Sant'Andrea）是威尼斯潟湖入口处的一座关键海岸防御工事，旨在保护城市免受来自海上的威胁，尤其是奥斯曼帝国的扩张压力。这一时期，威尼斯面临着维持其地中海贸易霸权与应对日益增长的安全挑战的双重压力，加强本土防御是其重要的战略考量。

### 完整事件代码
```plaintext
flavor_ven.9 = {
	type = country_event
	title = flavor_ven.9.title
	desc = flavor_ven.9.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1545.1.1
		to = 1600.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:venice
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_ven.9.a
		historical_option = yes
		location:venice = {
			construct_building = {
				building_type = building_type:fortezza_di_sant_andrea
			}
		}
	}
	option = {
		name = flavor_ven.9.b
		add_prestige = prestige_weak_penalty
	}
}
```