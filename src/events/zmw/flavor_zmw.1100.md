## [flavor_zmw.1100] 安东尼奥·费尔南德斯来到津巴布韦

### 时间范围
**1500.1.1 - 1540.1.1**，每月有 **1%** 的概率触发。

### 触发条件
- 津巴布韦（ZMW）必须拥有一位统治者（`has_ruler = yes`）。
- 必须存在至少一个国家满足以下所有条件：
  - 宗教为天主教（`religion:catholic`）。
  - 主要或已接受的文化为葡萄牙文化（`has_primary_or_accepted_culture = culture:portuguese`）。
  - 在 **津巴布韦地区（region:zimbabwe_region）** 或 **斯瓦希里海岸地区（region:swahili_coast_region）** 拥有存在度（`has_presence_in`）。

### 关键效果
**选项 A：`flavor_zmw.1100.a`**
- **历史选项**：是（`historical_option = yes`）。
- 将创建的角色 **安东尼奥·费尔南德斯** 移动到津巴布韦（`move_country = root`）。
- 触发目标国家（符合条件的葡萄牙天主教国家）的事件 **`flavor_zmw.1101`**，延迟20天。

**选项 B：`flavor_zmw.1100.b`**
- 将创建的角色 **安东尼奥·费尔南德斯** 移动到符合条件的葡萄牙天主教国家（`move_country = scope:target_country`）。

### 背景介绍
16世纪初，葡萄牙帝国正沿着非洲东海岸扩张其贸易网络和影响力。作为探险家和商人，安东尼奥·费尔南德斯代表了这一时期葡萄牙向非洲内陆，特别是津巴布韦地区（当时可能指大津巴布韦或周边王国）渗透的努力。他的到来可能旨在建立贸易联系、传播天主教，或为葡萄牙王室收集该地区的情报。此事件反映了葡萄牙在印度洋贸易圈扩张背景下，与非洲内陆文明早期接触的历史片段。

### 完整事件代码
```plaintext
flavor_zmw.1100 = { #Antonio Fernandes comes to Zimbabwe
	type = country_event
	title = flavor_zmw.1100.title
	desc = flavor_zmw.1100.desc
	historical_info = flavor_zmw.1100.historical_info

	fire_only_once = yes

	dynamic_historical_event = {
		tag = ZMW
		from = 1500.1.1
		to = 1540.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:burghers_estate }

		create_character = {
			first_name = name_anthony
			last_name = Fernandes
			min_age = 30 #birthdate unknown
			birth_location = location:lisbon
			culture = culture:portuguese
			adm = { 20 80 }
			dip = { 40 90 }
			mil = { 50 70 }
			estate = estate_type:burghers_estate
			create_in_limbo = yes
			save_scope_as = target_character
			script = antonio_fernandes_script
		}
		ruler = {
			save_scope_as = target_ruler
		}
		random_country = {
			limit = {
				religion = religion:catholic
				has_primary_or_accepted_culture = culture:portuguese
				OR = {
					has_presence_in = region:zimbabwe_region
					has_presence_in = region:swahili_coast_region
				}
			}
			save_scope_as = target_country
		}
	}

	trigger = {
		has_ruler = yes
		any_country = {
			religion = religion:catholic
			has_primary_or_accepted_culture = culture:portuguese
			OR = {
				has_presence_in = region:zimbabwe_region
				has_presence_in = region:swahili_coast_region
			}
		}
	}

	option = {
		name = flavor_zmw.1100.a
		historical_option = yes

		scope:target_character = {
			move_country = root
		}

		scope:target_country = {
			trigger_event_non_silently = {
				id = flavor_zmw.1101
				days = 20
			}
		}
	}

	option = {
		name = flavor_zmw.1100.b

		scope:target_character = {
			move_country = scope:target_country
		}
	}
}
```