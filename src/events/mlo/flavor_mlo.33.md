## flavor_mlo.33 翻新总督宫

### 时间范围
**1444.1.1 - 1504.12.30**（每月 1% 概率）

### 触发条件
- 国家拥有米兰（milano）地区。
- 米兰地区至少拥有以下建筑之一：
  - 共和议会（republican_assembly）
  - 皇家宫廷（royal_court）

### 关键效果
**选项 A：flavor_mlo.33.a**（历史选项）
- 获得大量威望（prestige_severe_bonus）。
- 获得大量政府点数（government_power_extreme_bonus）。
- 社会价值观向“中央集权 vs 地方分权”的左侧移动（societal_value_move_to_left）。
- 米兰地区发展度小幅提升（development_weak_bonus）。
- 损失大量金钱（金钱效果缩放比例为 -3）。

**选项 B：flavor_mlo.33.b**
- 损失少量威望（prestige_weak_penalty）。
- 损失少量政府点数（government_power_mild_penalty）。

### 背景介绍
在米兰公国（或米兰共和国）时期，总督宫（Palazzo Ducale）作为统治中心，其建筑状况直接反映了国家的权威与繁荣。15世纪中后期，随着米兰政治地位的巩固和经济的增长，翻新这座标志性宫殿成为彰显国力、强化中央集权的重要举措。该事件模拟了米兰统治者面临的抉择：是投入巨资修缮宫殿以提升国家声望和行政效率，还是出于财政考虑维持现状。

### 完整事件代码
```plaintext
flavor_mlo.33 = { #Renovating the Palazzo Ducale
	type = country_event
	title = flavor_mlo.33.title
	desc = flavor_mlo.33.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = MLO
		from = 1444.1.1
		to = 1504.12.30
		monthly_chance = 1
	}

	trigger = {
		owns = location:milano
		location:milano = {
			OR = {
				has_building_with_at_least_one_level = republican_assembly
				has_building_with_at_least_one_level = royal_court
			}
		}
	}

	illustration_tags = {
        10 = happy
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:milano = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_mlo.33.a
		historical_option = yes

		add_prestige = prestige_severe_bonus
		add_government_power = government_power_extreme_bonus
		change_societal_value = {
			type = centralization_vs_decentralization
			value = societal_value_move_to_left
		}
		scope:target_location = {
			change_development = development_weak_bonus
		}
		change_gold_effect = { scale = -3 }
	}

	option = {
		name = flavor_mlo.33.b

		add_prestige = prestige_weak_penalty
		add_government_power = government_power_mild_penalty
	}
}
```