## [flavor_cas.1700] 伊比利亚联姻

### 时间范围
- **触发时间窗口**：1350.1.1 - 1837.1.1
- **触发概率**：每月 1% 概率

### 触发条件
事件仅在满足以下所有条件时可能发生：
- 国家 `CAS`（卡斯蒂利亚）存在。
- 国家 `CAS` 的宗教为天主教 (`religion:catholic`)。
- 国家 `CAS` 的统治者已婚。
- 国家 `CAS` 的政府类型为君主制 (`government_type:monarchy`)。
- 国家 `ARA`（阿拉贡）存在。
- 国家 `ARA` 的政府类型为君主制。
- 国家 `ARA` 的宗教为天主教。
- 国家 `ARA` 拥有统治者。
- 国家 `ARA` 的统治者已婚。
- 国家 `ARA` 统治者的第一配偶与 `CAS` 统治者的第一配偶为同一人。

### 关键效果
- **选项名称**：`flavor_cas.1700.a`
- **效果**：
  - `CAS` 对 `ARA` 添加名为 `spa_iberian_wedding` 的意见修正。
  - `ARA` 对 `CAS` 添加名为 `spa_iberian_wedding` 的意见修正。

### 背景介绍
此事件模拟了历史上著名的“伊比利亚联姻”，即卡斯蒂利亚与阿拉贡王室通过婚姻联合，为未来西班牙的统一奠定基础的关键时刻。在游戏中，当两国均为天主教君主国，且统治者恰好与同一人结婚时，此事件可能触发，象征着两个王国之间通过王室纽带建立了紧密的政治联盟。

### 完整事件代码
```pdx
flavor_cas.1700 = {
	type = country_event
	title = flavor_cas.1700.title
	desc = flavor_cas.1700.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CAS
		from = 1350.1.1
		to = 1837.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = happy
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_character
		}
		c:ARA = {
			ruler = {
				save_scope_as = target_spouse
			}
		}
	}

	trigger = {
		country_exists  = c:ARA
		religion = religion:catholic
		ruler ?= {
			is_married = yes
		}
		government_type = government_type:monarchy
		c:ARA = {
			government_type = government_type:monarchy
			religion = religion:catholic
			has_ruler = yes
			ruler = {
				is_married = yes
				first_spouse ?= root.ruler.first_spouse
			}
		}
	}

	option = {
		name = flavor_cas.1700.a

		root = {
			add_opinion = {
				target = c:ARA
				modifier = spa_iberian_wedding
			}
		}
		c:ARA = {
			add_opinion = {
				target = root modifier = spa_iberian_wedding
			}
		}
	}
}
```