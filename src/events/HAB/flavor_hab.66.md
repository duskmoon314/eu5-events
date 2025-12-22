## flavor_hab.66 冈达卡尔·冯·列支敦士登登场

### 时间范围
**1620.1.1 - 1650.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
- 国家必须满足以下条件之一：
  - 已拥有 `geheimrat` 科技。
  - 已采用政府改革 `hab_geheimer_rat`。
  - 已采用政府改革 `privy_council`。
- 同时满足以下条件之一：
  - 列支敦士登王朝 (`von_Liechtenstein_dynasty`) 不存在。
  - 列支敦士登王朝存在，且王朝中至少有一位男性成年角色（年龄大于30岁），该角色不是统治者、不是继承人，并且不是以下特定人物：
    - `hab_karl_liechtenstein`
    - `hab_maximilian_liechtenstein`
    - `hab_wenceslas_liechtenstein`

### 关键效果
- **选项 A (历史选项)**：
  - 提升贵族阶层 (`nobles_estate`) 的满意度，增加量为 `estate_satisfaction_weak_bonus`。
  - 将事件创建的角色 `Gundakar`（已保存为 `target_character`）移动至本国。

### 背景介绍
此事件模拟了冈达卡尔·冯·列支敦士登在17世纪上半叶登上哈布斯堡王朝政治舞台的历史进程。列支敦士登家族是神圣罗马帝国的重要贵族世家，长期服务于哈布斯堡宫廷。冈达卡尔作为家族成员，在帝国枢密院或类似中央集权机构（如秘密委员会或枢密院）改革后，有机会进入国家权力核心，其登场反映了当时贵族阶层通过行政服务巩固自身地位并与君主合作的政治模式。

### 完整事件代码
```txt
flavor_hab.66 = { #Gundakar von Liechtenstein
	type = country_event
	title = flavor_hab.66.title
	desc = flavor_hab.66.desc

	fire_only_once = yes

	historical_info = flavor_hab.66.historical_info

	dynamic_historical_event = {
		tag = HAB
		from = 1620.1.1
		to = 1650.1.1
		monthly_chance = 10
	}

	trigger = {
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
                    this != character:hab_karl_liechtenstein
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
		
		create_character = {
			first_name = Gundakar
			birth_date = 1580.1.30
			birth_location = location:hodonin
			dynasty = dynasty:von_Liechtenstein_dynasty
			estate = estate_type:nobles_estate
			adm = { 50 70 }
			dip = { 50 90 }
			mil = { 20 70 }
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
			script = hab_gundakar_liechtenstein
		}
	}

	option = {
		name = flavor_hab.66.a
		historical_option = yes
		add_estate_satisfaction = {
			type = estate_type:nobles_estate
			value = estate_satisfaction_weak_bonus
		}
		scope:target_character = {
			move_country = root
		}
	}
}
```