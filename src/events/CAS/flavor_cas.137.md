## [flavor_cas.137] 巴利亚多利德王室法庭与总理府

### 时间范围
1370.1.1 - 1400.1.1
- **触发概率**：每月 1% 概率

### 触发条件
- 国家拥有巴利亚多利德（valladolid）地区。
- 巴利亚多利德地区尚未建造 `royal_audience_and_chancery`（王室法庭与总理府）建筑。
- 国家政府类型为君主制（monarchy）。

### 关键效果
**选项 A：`flavor_cas.137.a`（历史选项）**
- 获得少量政府力量加成（`government_power_mild_bonus`）。
- 获得少量稳定度加成（`stability_mild_bonus`）。
- 在巴利亚多利德地区：
  - 获得大量繁荣度加成（`prosperity_severe_bonus`）。
  - 建造 `royal_audience_and_chancery`（王室法庭与总理府）建筑。

**选项 B：`flavor_cas.137.b`**
- 获得少量政府力量惩罚（`government_power_mild_penalty`）。
- 获得少量稳定度惩罚（`stability_mild_penalty`）。

### 背景介绍
该事件反映了14世纪后期卡斯蒂利亚王国（及其后继者西班牙）在巴利亚多利德设立王室法庭与总理府的历史进程。作为王室行政与司法权力的重要象征，该机构的建立旨在加强中央集权，提升王室对地方事务的管理效率，并促进所在地区的经济繁荣与稳定。

### 完整事件代码
```plaintext
flavor_cas.137 = { #Royal Audience and Chancery of Valladolid
	type = country_event
	title = flavor_cas.137.title
	desc = flavor_cas.137.desc
	fire_only_once = yes

	historical_info = flavor_cas.137.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1370.1.1
		to = 1400.1.1
		monthly_chance = 1
	}

	trigger = {
		owns = location:valladolid
		location:valladolid = {
			NOT = {
				has_building = building_type:royal_audience_and_chancery
			}
		}
		government_type = government_type:monarchy
	}

	immediate = {
		location:valladolid = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_cas.137.a
		historical_option = yes
		add_government_power = government_power_mild_bonus
		add_stability = stability_mild_bonus
		location:valladolid = {
			change_prosperity = prosperity_severe_bonus
			construct_building = {
				building_type = building_type:royal_audience_and_chancery
			}
		}
	}

	option = {
		name = flavor_cas.137.b
		add_government_power = government_power_mild_penalty
		add_stability = stability_mild_penalty
	}
}
```