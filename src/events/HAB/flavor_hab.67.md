## flavor_hab.67 卡尔·冯·利希滕施泰因登场

### 时间范围
**1620.1.1 - 1650.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
- 国家必须拥有一位统治者。
- 国家必须满足以下条件之一：
  - 拥有 `geheimrat` 科技。
  - 拥有政府改革 `hab_geheimer_rat`。
  - 拥有政府改革 `privy_council`。
- 必须满足以下条件之一：
  - `von_Liechtenstein_dynasty` 王朝不存在。
  - 或者，`von_Liechtenstein_dynasty` 王朝中存在一位满足以下所有条件的男性成年角色：
    - 不是继承人。
    - 不是统治者。
    - 不是女性。
    - 已成年。
    - 年龄大于30岁。
    - 不是角色 `hab_gundakar_liechtenstein`。
    - 不是角色 `hab_maximilian_liechtenstein`。
    - 不是角色 `hab_wenceslas_liechtenstein`。

### 关键效果
- **选项 A (历史选项)**：
  - 获得少量正统性加成 (`legitimacy_mild_bonus`)。
  - 将事件中创建的 `target_character`（卡尔·冯·利希滕施泰因）移动到本国。

### 背景介绍
此事件模拟了卡尔·冯·利希滕施泰因 (Karl von Liechtenstein) 在哈布斯堡宫廷中登场的历史可能性。他出生于1569年，来自利希滕施泰因家族，该家族是神圣罗马帝国中一个历史悠久且颇具影响力的贵族世家。在三十年战争（1618-1648）的动荡时期，像卡尔这样有能力且背景深厚的贵族，对于巩固君主权威、管理国家事务具有重要价值。事件设定在1620年至1650年间触发，反映了哈布斯堡君主国在此时期整合贵族力量、强化中央治理的历史进程。

### 完整事件代码
```txt
flavor_hab.67 = { #Karl von Liechtenstein
	type = country_event
	title = flavor_hab.67.title
	desc = flavor_hab.67.desc

	fire_only_once = yes

	historical_info = flavor_hab.67.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1620.1.1
		to = 1650.1.1
		monthly_chance = 10
	}

	trigger = {
		has_ruler = yes
		OR = {
			has_advance = geheimrat
			has_reform = government_reform:hab_geheimer_rat
			has_reform = government_reform:privy_council
		}
		OR = {
            NOT = {
                dynasty_exists = von_Liechtenstein_dynasty
            }
            dynasty:von_Liechtenstein_dynasty = {
                any_character_in_dynasty = {
                    is_heir = no
                    is_ruler = no
                    is_female = no
                    is_adult = yes
                    age_in_years > 30
                    this != character:hab_gundakar_liechtenstein
                    this != character:hab_maximilian_liechtenstein
                    this != character:hab_wenceslas_liechtenstein
                }
            }
        }
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = {
			save_scope_as = target_ruler
		}

		create_character = {
			first_name = name_charles
			birth_date = 1569.7.30
			birth_location = location:hodonin
			dynasty = dynasty:von_Liechtenstein_dynasty
			estate = estate_type:nobles_estate
			adm = { 50 70 }
			dip = { 50 90 }
			mil = { 20 70 }
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
			script = hab_karl_liechtenstein
		}
	}

	option = {
		name = flavor_hab.67.a
		historical_option = yes
		add_legitimacy = legitimacy_mild_bonus
		scope:target_character = {
			move_country = root
		}
	}
}
```