## flavor_hab.68 马克西米利安·冯·列支敦士登登场

### 时间范围
**1620.1.1 - 1650.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
事件仅对 **HAB**（奥地利）国家触发，且需满足以下所有条件：
*   国家必须满足以下至少一项：
    *   拥有 `geheimrat` 科技。
    *   拥有政府改革 `hab_geheimer_rat`。
    *   拥有政府改革 `privy_council`。
*   同时满足以下至少一项：
    *   列支敦士登王朝 (`von_Liechtenstein_dynasty`) **不存在**。
    *   列支敦士登王朝 (`von_Liechtenstein_dynasty`) **存在**，且王朝中至少有一位满足以下所有条件的男性成年成员：
        *   不是继承人。
        *   不是统治者。
        *   年龄大于30岁。
        *   不是特定人物 `hab_karl_liechtenstein`。
        *   不是特定人物 `hab_gundakar_liechtenstein`。
        *   不是特定人物 `hab_wenceslas_liechtenstein`。

### 关键效果
*   **历史选项**：选择 `flavor_hab.68.a`
    *   获得 **陆军传统小幅增益** (`add_army_tradition = army_tradition_mild_bonus`)。
    *   事件创建的人物 `target_character`（马克西米利安·冯·列支敦士登）将：
        *   加入你的国家 (`move_country = root`)。
        *   获得一个随机的 **将领特质** (`add_random_trait_from_category = general`)。
        *   获得一个持续 **1年** 的修正 `refuses_to_serve_in_cabinet`（拒绝在内阁任职），该修正会叠加并延长持续时间 (`mode = add_and_extend`)。

### 背景介绍
此事件模拟了马克西米利安·冯·列支敦士登（1578-1643）在三十年战争期间为哈布斯堡王朝效力的历史。他是一位杰出的军事指挥官，在帝国军队中担任要职，并因其在战场上的成功而获得封地。事件反映了哈布斯堡宫廷在战争期间从贵族家族中招募有能力的军事人才，以加强其军队领导层。

### 完整事件代码
```txt
flavor_hab.68 = { #Maximilian von Liechtenstein
	type = country_event
	title = flavor_hab.68.title
	desc = flavor_hab.68.desc

	fire_only_once = yes

	historical_info = flavor_hab.68.historical_info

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
                    this != character:hab_gundakar_liechtenstein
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
			first_name = name_maximilian
			birth_date = 1578.11.6
			birth_location = location:hodonin
			dynasty = dynasty:von_Liechtenstein_dynasty
			estate = estate_type:nobles_estate
			adm = { 30 70 }
			dip = { 30 70 }
			mil = { 70 90 }
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
			script = hab_maximilian_liechtenstein
		}
	}

	option = {
		name = flavor_hab.68.a
		historical_option = yes
		add_army_tradition = army_tradition_mild_bonus
		scope:target_character = {
			move_country = root
			add_random_trait_from_category = general
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}
	}
}
```