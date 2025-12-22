## [flavor_cas.47] 萨拉曼卡学派

**时间范围**：1530.1.1 - 1580.1.1，每月 10% 概率触发

**触发条件**：
- 国家拥有 `salamanca` 地区。
- `salamanca` 地区已建有 `university`（大学）建筑。

**关键效果**：
- **选项 A (历史选项)**：
  - 文化获得 `cultural_tradition_mild_bonus`（文化传统轻度增益）与 `cultural_influence_mild_bonus`（文化影响力轻度增益）。
  - 在 `salamanca` 地区建造 `building_type:school_of_salamanca`（萨拉曼卡学派）建筑。
  - 设置变量 `cas_unlock_salamanca_events` 并显示自定义提示文本 `flavor_cas.47.tt.a`。
- **选项 B**：
  - 文化获得 `cultural_tradition_mild_penalty`（文化传统轻度惩罚）与 `cultural_influence_mild_penalty`（文化影响力轻度惩罚）。

**背景介绍**：
该事件反映了16世纪西班牙萨拉曼卡大学的学术繁荣。萨拉曼卡学派是当时欧洲重要的学术中心，尤其在神学、法学和经济学领域产生了深远影响，其思想对西班牙帝国的治理和国际法的发展起到了关键作用。事件模拟了卡斯提尔或西班牙选择支持这一学术传统所带来的文化影响。

**完整事件代码**：
```plaintext
flavor_cas.47 = { #The School of Salamanca
	type = country_event
	title = flavor_cas.47.title
	desc = flavor_cas.47.desc
	image = "gfx/interface/illustrations/institutions/legalism.dds"
	fire_only_once = yes

	historical_info = flavor_cas.47.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1530.1.1
		to = 1580.1.1
		monthly_chance = 10
	}

	trigger = {
		location:salamanca = {
			has_building = building_type:university
		}
		owns = location:salamanca
	}

	option = {
		name = flavor_cas.47.a
		historical_option = yes
		culture = {
			add_cultural_tradition = cultural_tradition_mild_bonus
			add_cultural_influence = cultural_influence_mild_bonus
		}
		location:salamanca = {
			construct_building = {
				building_type = building_type:school_of_salamanca
			}
		}
		custom_tooltip = {
			text = flavor_cas.47.tt.a
			set_variable = cas_unlock_salamanca_events
		}
	}

	option = {
		name = flavor_cas.47.b
		culture = {
			add_cultural_tradition = cultural_tradition_mild_penalty
			add_cultural_influence = cultural_influence_mild_penalty
		}
	}
}
```