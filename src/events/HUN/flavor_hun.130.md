## [flavor_hun.130] 安德烈斯·赫斯与《匈牙利编年史》

### 时间范围
- **起始日期**：1473年1月1日
- **结束日期**：1500年1月1日
- **触发概率**：每月 2% 概率

### 触发条件
- 国家已接纳 `printing_press`（印刷术）制度。

### 关键效果
- **选项**：`flavor_hun.130.a`
  - 增加 `prestige_mild_bonus`（少量威望）。
  - 在首都创建一件艺术品：
    - **艺术家**：`scope:target_artist`（即事件中创建的安德烈斯·赫斯）
    - **品质**：85
    - **类型**：`work_of_art_type:chronicle`（编年史）
    - **标识符**：`chronica_hungarorum`（《匈牙利编年史》）

### 背景介绍
此事件模拟了匈牙利人文主义者、历史学家安德烈斯·赫斯（Andreas Hess）在15世纪末的活动。赫斯于1473年在布达建立了匈牙利第一家印刷所，并出版了《匈牙利编年史》（Chronica Hungarorum），这是匈牙利历史上第一部印刷书籍。该事件反映了印刷术传入匈牙利后，对当地文化、学术传播以及国家声望的积极影响。

### 完整事件代码
```plaintext
flavor_hun.130 = {
	type = country_event
	title = flavor_hun.130.title
	desc = flavor_hun.130.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = HUN
		from = 1473.1.1
		to = 1500.1.1
		monthly_chance = 2
	}

	image = "gfx/interface/illustrations/institutions/scientific_revolution.dds"

	immediate = {
		create_character = {
			first_name = name_andrew
			last_name = Hess
			adm = 20
			dip = 20
			mil = 20
			artist_skill = 0.33
			artist = writer
			estate = estate_type:burghers_estate
			culture = culture:hungarian
			save_scope_as = target_artist
		}
	}

	trigger = {
		has_embraced_institution = institution:printing_press
	}

	option = {
		name = flavor_hun.130.a
		add_prestige = prestige_mild_bonus
		capital = {
			create_art = {
				artist = scope:target_artist
				quality = 85
				type = work_of_art_type:chronicle
				key = chronica_hungarorum
			}
		}
	}
}
```