## [flavor_oma.9] 阿曼法拉吉灌溉系统建设

### 时间范围
1500.1.1 - 1700.1.1，每月 5% 概率触发

### 触发条件
- 控制尼兹瓦地区（`owns = location:nizwa`）

### 关键效果
**选项 A：`flavor_oma.9.a`**
- 在尼兹瓦地区建造一座“阿曼法拉吉”建筑（`building_type:oma_falaj`），成本倍率为 1。
- 设置变量 `oma_unlock_later_falaj_event`。

**选项 B：`flavor_oma.9.b`**
- 获得少量威望惩罚（`add_prestige = prestige_mild_penalty`）。

### 背景介绍
该事件反映了16至18世纪阿曼地区（尤其是尼兹瓦周边）对传统水利灌溉系统“法拉吉”的持续建设与维护。法拉吉是一种古老的地下引水渠网络，对于在干旱的阿拉伯半岛进行可持续农业和定居至关重要。事件模拟了阿曼统治者面临的选择：投资建设这一关键基础设施以促进农业发展，或选择其他路径并可能承受一定的威望损失。

### 完整事件代码
```plaintext
flavor_oma.9 = {
	hide_portraits = yes
	type = country_event
	title = flavor_oma.9.title
	desc = flavor_oma.9.desc

	historical_info = flavor_oma.9.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = OMA
		from = 1500.1.1
		to = 1700.1.1
		monthly_chance = 5
	}

	trigger = {
		owns = location:nizwa
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		location:niwa = {
			save_scope_as = target_location
		}
	}

	option = {
		name = flavor_oma.9.a

		location:nizwa = {
			construct_building = {
				building_type = building_type:oma_falaj
				cost_multiplier = 1
			}
		}

		set_variable = oma_unlock_later_falaj_event
	}

	option = {
		name = flavor_oma.9.b

		add_prestige = prestige_mild_penalty
	}
}
```