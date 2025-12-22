## flavor_khm.1001 吴哥巴莱被毁

**时间范围**：1350.1.1 - 1390.1.1，每月 1% 概率触发

**触发条件**：
- 国家拥有 `angkor` 地区。
- 国家拥有变量 `khm_baray_in_disrepair`。

**关键效果**：
- **选项 A** (`flavor_khm.1001.a`)：
  - 国家稳定性小幅下降 (`add_stability = stability_mild_penalty`)。
  - 在 `angkor` 地区：
    - 摧毁由所有者建造的 `khmer_baray` 类型建筑 (`destroy_building = "building(building_type:khmer_baray|owner)"`)。
    - 地区繁荣度严重下降 (`change_prosperity = prosperity_severe_penalty`)。

**背景介绍**：
此事件模拟了高棉帝国吴哥巴莱（一种大型蓄水池和灌溉系统）的毁坏。巴莱是吴哥文明农业和城市供水的核心工程，其损毁通常与维护缺失、战争破坏或环境变迁有关，标志着吴哥地区水利管理和农业经济的衰退，对高棉王国的稳定与繁荣造成直接打击。

**完整事件代码**：
```txt
flavor_khm.1001 = { #Baray of Angkor is destroyed
	type = country_event
	title = flavor_khm.1001.title
	desc = flavor_khm.1001.desc
	

	fire_only_once = yes

	dynamic_historical_event = {
		tag = KHM
		from = 1350.1.1 
		to = 1390.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	trigger = {
		owns = location:angkor
		has_variable = khm_baray_in_disrepair
	}

	option = {
		name = flavor_khm.1001.a

		add_stability = stability_mild_penalty
		location:angkor = {
			destroy_building = "building(building_type:khmer_baray|owner)"
			change_prosperity = prosperity_severe_penalty
		}
	}
}
```