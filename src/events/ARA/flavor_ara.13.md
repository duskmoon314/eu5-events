## [flavor_ara.13] 皇家编年史官

### 时间范围
- **发生时间**：1540.1.1 - 1570.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- 国家必须拥有君主 (`has_ruler = yes`)

### 关键效果
**选项 A (历史选项)**
- 名称：`flavor_ara.13.a`
- 效果：
  - 损失金钱（规模为 -6）
  - 将创建的人物 `Hieronymus Zurita` 移动至本国

**选项 B**
- 名称：`flavor_ara.13.b`
- 效果：
  - 获得少量威望惩罚 (`prestige_mild_penalty`)
  - 隐藏效果：静默杀死创建的人物 `Hieronymus Zurita`

### 背景介绍
该事件模拟了16世纪中叶，阿拉贡王国或西班牙宫廷中关于任命皇家编年史官的历史情境。事件核心围绕历史人物赫罗尼莫·苏里塔（Hieronymus Zurita）展开，他是一位阿拉贡裔的作家与学者，以其编撰的《阿拉贡王国编年史》而闻名。事件反映了当时君主在宫廷文化建设、历史记录与财政支出之间的抉择。

### 完整事件代码
```plaintext
flavor_ara.13 = { #The Royal Chronicler
	type = country_event
	title = flavor_ara.13.title
	desc = flavor_ara.13.desc
	fire_only_once = yes
	historical_info = flavor_ara.13.historical_info

	dynamic_historical_event = {
		tag = ARA
		tag = SPA
		from = 1540.1.1
		to = 1570.1.1
		monthly_chance = 10
	}
	
	illustration_tags = {
		10 = regular
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler = { save_scope_as = target_ruler }
		create_character = {
			first_name = name_hieronymus
			last_name = Zurita
			birth_date = 1512.12.4
			birth_location = location:zaragoza
			estate = estate_type:burghers_estate
			adm = { 20 70 }
			dip = { 20 90 }
			mil = { 20 30 }
			artist_skill = 0.80
			culture = culture:aragonese
			artist = writer
			save_scope_as = target_character
			create_in_limbo = yes
		}
	}

	trigger = {
		has_ruler = yes
	}

	option = {
		name = flavor_ara.13.a
		historical_option = yes
		change_gold_effect = { scale = -6 }
        scope:target_character = {
            move_country = root
		}
	}

	option = {
		name = flavor_ara.13.b
		add_prestige = prestige_mild_penalty
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```