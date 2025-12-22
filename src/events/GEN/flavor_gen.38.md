## [flavor_gen.38] 热那亚建筑师加莱亚佐·阿莱西登场

### 时间范围
- **触发窗口**：1542.1.1 - 1572.12.30
- **触发概率**：每月 5% 概率

### 触发条件
- 国家必须拥有热那亚地区（`location:genoa`）。

### 关键效果
- **选项**：`flavor_gen.38.a`
- **效果**：
  - 将一位名为 **加莱亚佐·阿莱西**（Galeazzo Alessi）的杰出建筑师引入你的国家。
  - 该人物属性如下：
    - 行政（ADM）：17
    - 外交（DIP）：18
    - 军事（MIL）：18
    - 艺术家技能（`artist_skill`）：0.80
    - 艺术家类型（`artist`）：建筑师（`architect`）
    - 出生日期：1512.1.1
    - 出生地：佩鲁贾地区（`location:perugia`）
    - 所属阶层：市民阶层（`estate_type:burghers_estate`）

### 背景介绍
此事件模拟了文艺复兴晚期，热那亚共和国吸引杰出建筑师加莱亚佐·阿莱西的历史可能性。阿莱西是16世纪意大利著名的建筑师，其作品融合了古典主义与文艺复兴风格，对热那亚及意大利北部的建筑发展产生了重要影响。若热那亚在此期间保持独立并控制其核心地区，则有机会招揽这位大师，为其城市建设与国家威望增添光彩。

### 完整事件代码
```pdx
flavor_gen.38 = {
	type = country_event
	title = flavor_gen.38.title
	desc = flavor_gen.38.desc
	
	fire_only_once = yes
	dynamic_historical_event = {
		tag = GEN
		from = 1542.1.1
		to = 1572.12.30
		monthly_chance = 5
	}
	
	trigger = {
		owns = location:genoa
	}
	image = "gfx/interface/illustrations/institutions/renaissance.dds"
	immediate = {
		create_character = {
			first_name = name_galahad
			last_name = Alessi
			estate = estate_type:burghers_estate
			adm = 17
			dip = 18
			mil = 18
			birth_date = 1512.1.1
			birth_location = location:perugia
			artist_skill = 0.80
			artist = architect
			save_scope_as = artist_character
			create_in_limbo = yes
		}
	}

	#Excellent
	option = {
		name = flavor_gen.38.a
		scope:artist_character = {
			move_country = root
		}
	}
}
```