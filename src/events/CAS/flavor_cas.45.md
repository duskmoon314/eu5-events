## flavor_cas.45 寻求宏伟愿景的建筑师

### 时间范围
- **事件发生窗口**：1560.1.1 - 1570.1.1
- **触发概率**：每月 1% 概率

### 触发条件
- 国家必须拥有一位统治者 (`has_ruler = yes`)

### 关键效果
**选项 A (flavor_cas.45.a)**
- **历史选项**：是 (`historical_option = yes`)
- 效果：
  - 国库减少 3 个月收入 (`change_gold_effect = { scale = -3 }`)
  - 将建筑师胡安·德·埃雷拉 (`scope:target_character`) 招募至本国

**选项 B (flavor_cas.45.b)**
- 效果：
  - 国家声望受到轻微惩罚 (`add_prestige = prestige_mild_penalty`)
  - **隐藏效果**：静默处决建筑师胡安·德·埃雷拉 (`kill_character_silently = scope:target_character`)

### 背景介绍
此事件模拟了西班牙帝国在16世纪中叶寻找一位能实现其宏伟建筑愿景的建筑师的历史情境。胡安·德·埃雷拉是文艺复兴时期西班牙著名的建筑师和数学家，以其严谨、宏伟且极具影响力的建筑风格（后世称为“埃雷拉风格”）而闻名。他参与了埃斯科里亚尔修道院等标志性建筑的设计，其作品深刻体现了西班牙哈布斯堡王朝的权力与宗教虔诚。事件反映了统治者面临的选择：是投入资源招募这位天才建筑师，还是出于成本或其他考虑拒绝他。

### 事件代码
```txt
flavor_cas.45 = { #Seeking an Architect of Grand Vision
	type = country_event
	title = flavor_cas.45.title
	desc = flavor_cas.45.desc

	fire_only_once = yes

	historical_info = flavor_cas.45.historical_info

	dynamic_historical_event = {
		tag = CAS
		tag = SPA
		from = 1560.1.1
		to = 1570.1.1
		monthly_chance = 1
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}
	
	immediate = {
		create_character = {
			first_name = name_john
			last_name = de_Herrera
			birth_date = 1530.1.1
			birth_location = location:san_vicente_barquera
			culture = culture:leonese
			adm = { 80 95 }
			dip = { 20 90 }
			mil = { 20 40 }
			estate = estate_type:burghers_estate
			artist_skill = 0.9
			artist = architect
			create_in_limbo = yes
			save_scope_as = target_character
			script = cas_de_herrera
		}
		ruler = {
			save_scope_as = target_ruler
		}
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
	}

	trigger = {
		has_ruler = yes
	}

	option = {
		name = flavor_cas.45.a
		historical_option = yes
		change_gold_effect = { scale = -3 }
		scope:target_character = {
			move_country = root
		}
	}

	option = {
		name = flavor_cas.45.b
		add_prestige = prestige_mild_penalty
		hidden_effect = {
			kill_character_silently = scope:target_character
		}
	}
}
```