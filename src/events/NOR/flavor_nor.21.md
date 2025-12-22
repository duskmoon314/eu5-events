## flavor_nor.21 彼得·托登舍尔德登场

### 时间范围
1711年1月1日 - 1720年1月1日，每月 5% 概率触发

### 触发条件
- 拥有尼达罗斯（Nidaros）地区
- 拥有的港口数量 ≥ 3

### 关键效果
- **历史选项**：选择此选项将获得少量威望加成（`prestige_mild_bonus`）

### 背景介绍
此事件标志着彼得·托登舍尔德（Peter Tordenskiold）在历史上的登场。托登舍尔德是18世纪初挪威著名的海军英雄，以其在丹麦-挪威联合王国海军服役期间的英勇战绩而闻名，尤其是在大北方战争期间对抗瑞典舰队的行动中表现出色。他的登场为挪威的海军力量注入了杰出的领导人才。

### 完整事件代码
```pdx
flavor_nor.21 = {
	type = country_event
	title = flavor_nor.21.title
	desc = flavor_nor.21.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = NOR
		from = 1711.1.1
		to = 1720.1.1
		monthly_chance = 5
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		create_character = {
			first_name = name_peter
			last_name = Tordenskiold
			estate = estate_type:nobles_estate
			adm = 90
			dip = 95
			mil = 90
			birth_location = location:nidaros
			birth_date = 1690.10.28
			culture = culture:norwegian
			script = nor_tordenskiold
			add_trait = trait:ironside
			save_scope_as = tordenskiold
		}
	}

	trigger = {
		owns = location:nidaros
		num_of_ports >= 3
	}

	option = {
		name = flavor_nor.21.a
		add_prestige = prestige_mild_bonus
	}
}
```