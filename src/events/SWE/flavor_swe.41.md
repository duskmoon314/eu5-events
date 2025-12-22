## flavor_swe.41 哥德堡的建立

### 时间范围
**1620.1.1 - 1680.1.1**，每月有 **10%** 的概率触发。

### 触发条件
- 国家 **拥有** `utlandet` 地区。
- `amsterdam` 地区的 **主流文化** 为 `low_franconian`（低地法兰克文化）。

### 关键效果
**选项：** `flavor_swe.41.a`
（此选项为历史选项，`historical_option = yes`）

1.  **对 `utlandet` 地区的效果：**
    *   如果该地区当前等级为 `rural_settlement`（乡村定居点），则将其提升为 `town`（城镇）。
    *   将该地区重命名为 `goteborg`（哥德堡）。
    *   为该地区提供 **最高级别的发展度加成** (`development_ultimate_bonus`)。
    *   为该地区提供 **显著级别的繁荣度加成** (`prosperity_severe_bonus`)。

2.  **人口迁移效果：**
    *   触发一次为期 **24个月** 的人口迁移。
    *   迁移来源：`amsterdam` 地区所在的省份。
    *   迁移目标：`utlandet` 地区。
    *   迁移人口：文化为 `low_franconian`（低地法兰克文化）的 `burghers`（市民阶层）。
    *   迁移比例：**5%**。

### 背景介绍
此事件模拟了瑞典在17世纪吸引荷兰商人与工匠移民，并在其西海岸建立重要港口城市哥德堡的历史进程。当时，荷兰是欧洲的商业与航运中心，拥有先进的造船技术和庞大的贸易网络。瑞典为了发展本国经济、获取大西洋出海口并挑战丹麦在卡特加特海峡的贸易垄断地位，积极招揽荷兰移民，利用他们的资本、技术和商业联系，将原本的乌特兰代特地区建设成为一个繁荣的贸易枢纽和海军基地。哥德堡的建立极大地增强了瑞典的海洋实力和商业竞争力。

### 完整事件代码
```plaintext
flavor_swe.41 = {
	type = country_event

	title = flavor_swe.41.title
	desc = flavor_swe.41.desc

	historical_info = flavor_swe.41.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1620.1.1
		to = 1680.1.1
		monthly_chance = 10
	}

	trigger = {
		owns = location:utlandet
		location:amsterdam = {
			dominant_culture = culture:low_franconian
		}
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}
	
	option = {
		name = flavor_swe.41.a
		location:utlandet = {
			if = {
				limit = {
					location_rank = location_rank:rural_settlement
				}
				change_location_rank = location_rank:town
			}

			rename_location = goteborg
			change_development = development_ultimate_bonus
			change_prosperity = prosperity_severe_bonus
		}

		add_migration = {
			owner = this
			from = location:amsterdam.province_definition
			to_location = location:utlandet
			culture = culture:low_franconian
			type = pop_type:burghers
			amount = 0.05
			months = 24
		}
	}
}
```