## [flavor_nor.22] 关键人物登场

**时间范围**：1650.1.1 - 1675.1.1（每月 5% 概率）

**触发条件**：
- 国家拥有至少 3 个港口 (`num_of_ports >= 3`)

**关键效果**：
- **历史选项**：选择后获得少量威望加成 (`add_prestige = prestige_mild_bonus`)。

**背景介绍**：
此事件模拟了17世纪中叶，一位杰出的挪威海军将领科特·阿德勒（Cort Adeler）登上历史舞台。阿德勒出生于1622年，以其在荷兰东印度公司和丹麦-挪威联合王国海军中的卓越服务而闻名。事件发生的时间窗口（1650-1675年）正值他职业生涯的巅峰期，他参与了对抗瑞典的战争，并在后来为丹麦-挪威海军现代化做出了重要贡献。该事件旨在为满足一定海上实力的挪威增添一位具有高能力的海军指挥官。

**完整事件代码**：
```pdx
flavor_nor.22 = {
	type = country_event
	title = flavor_nor.22.title
	desc = flavor_nor.22.desc
	fire_only_once = yes

	dynamic_historical_event = {
		tag = NOR
		from = 1650.1.1
		to = 1675.1.1
		monthly_chance = 5
	}

	trigger = {
		num_of_ports >= 3
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
		create_character = {
			first_name = Cort
			last_name = Adeler
			estate = estate_type:nobles_estate
			adm = 75
			dip = 80
			mil = 75
			birth_location = location:skien
			birth_date = 1622.12.16
			culture = culture:norwegian
			add_trait = trait:level_headed
			save_scope_as = cort_adeler
		}
	}

	option = {
		name = flavor_nor.22.a
		add_prestige = prestige_mild_bonus
	}
}
```