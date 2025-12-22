## flavor_ven_papal_interdicts.1001 教皇对威尼斯的禁令

### 时间范围
- **起始日期**：未指定 (`from` 字段缺失)
- **结束日期**：未指定 (`to` 字段缺失)
- **触发概率**：未指定 (`monthly_chance` 字段缺失)

### 触发条件
- **事件类型**：国家事件 (`type = country_event`)
- **触发对象**：未在代码中明确指定，但事件效果针对国家 `c:VEN`（威尼斯）。

### 关键效果
- **选项名称**：`flavor_ven_papal_interdicts.1001.a`
- **效果**：
  - 对目标国家 `c:VEN`（威尼斯）获得一个宣战理由 (`add_casus_belli`)。
  - **宣战理由类型**：征服省份 (`casus_belli:cb_conquer_province`)。
  - **目标省份**：事件触发时，由威尼斯控制的、在托斯卡纳、艾米利亚或马尔凯地区中人口最多的省份 (`scope:venice_target.province`)。

### 背景介绍
此事件模拟了历史上教皇对威尼斯共和国实施禁令（Interdict）后可能引发的紧张局势。教皇的禁令是一种严厉的宗教制裁，旨在迫使威尼斯服从教廷的权威。作为回应，受影响的国家（在此事件中未明确，但效果是针对威尼斯的）可能获得对威尼斯特定领土的宣称，为军事行动提供理由。事件聚焦于威尼斯在意大利中部（托斯卡纳、艾米利亚、马尔凯地区）的控制点，反映了该时期意大利半岛上教权与世俗政权之间的地缘政治冲突。

### 完整事件代码
```plaintext
flavor_ven_papal_interdicts.1001 = {
	type = country_event
	title = flavor_ven_papal_interdicts.1001.title
	desc = flavor_ven_papal_interdicts.1001.desc
	
	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		c:VEN = {
			ordered_owned_location = {
				limit = {
					OR = {
						area = area:tuscany_area
						area = area:emilia_area
						area = area:marche_area
					}
				}	

				order_by = population
				max = 1

				save_scope_as = venice_target
			}
		}
	}


	option = {
		name = flavor_ven_papal_interdicts.1001.a
		add_casus_belli =  { type = casus_belli:cb_conquer_province target = c:VEN province = scope:venice_target.province }
	}
}
```