## flavor_byz.5 圣地整合

### 时间范围
**1300.1.1 - 1800.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家宗教为 **东正教** (`religion = religion:orthodox`)。
- 拥有并完全控制 **巴勒斯坦地区** (`own_entire_province = province_definition:filastin_province`)。
- 正在对 **巴勒斯坦地区** 进行整合 (`is_integrating = province_definition:filastin_province`)。

### 关键效果
**选项：** `flavor_byz.5.a`
- 获得 **少量威望** (`add_prestige = prestige_mild_bonus`)。
- 在 **巴勒斯坦地区** 中，所有由玩家拥有的地块，其 **整合进度增加 50** (`change_integration_progress = 50`)。

### 背景介绍
作为东正教世界的中心，拜占庭帝国对圣地巴勒斯坦有着深厚的历史与宗教情感。当帝国重新控制这片土地并着手将其整合进帝国核心时，这一过程不仅具有行政意义，更是一次重大的宗教与政治胜利，能够显著提升帝国的威望，并加速该地区的文化与管理融合。

### 完整事件代码
```pdx
flavor_byz.5 = {
	type = country_event
	title = flavor_byz.5.title
	desc = flavor_byz.5.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = BYZ
		from = 1300.1.1
		to = 1800.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = happy
		10 = exterior
	}

	trigger = {
		religion = religion:orthodox
		own_entire_province = province_definition:filastin_province
		is_integrating = province_definition:filastin_province
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_byz.5.a
		add_prestige = prestige_mild_bonus
		province_definition:filastin_province = {
			every_location_in_province_definition = {
				limit = {
					owner = root
				}
				change_integration_progress = 50
			}
		}

	}
}
```