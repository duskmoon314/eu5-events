## flavor_tur.38 坎达利家族与哈立德·海雷丁的崛起

### 时间范围
**1360.1.1 - 1390.1.1**，每月有 **2%** 的概率触发。

### 触发条件
- 国家主流文化为 **土耳其文化**。
- 省份 **伊兹尼克** 的拥有者为本国。
- 省份 **伊兹尼克** 中至少存在一个 **土耳其文化** 的人口。

### 关键效果
**选项 A：任命他为维齐尔**
- **历史选项**
- 将创建的顾问角色 `advisor_character` 移动至本国。
- **阶层满意度**：`神职人员阶层` 满意度 **大幅降低**。

**选项 B：拒绝他的服务**
- **阶层满意度**：`神职人员阶层` 满意度 **小幅提升**。
- **社会价值观**：`神秘主义 vs 法学` 价值观向 **右侧（法学方向）** 轻微移动。
- **隐藏效果**：无声地杀死角色 `advisor_character`。

### 背景介绍
此事件模拟了奥斯曼帝国早期一个重要政治家族——坎达利家族的登场。在14世纪中后期，随着奥斯曼国家从边疆贝伊国向成熟帝国过渡，吸纳和管理来自安纳托利亚各地的土耳其精英成为关键。坎达利家族以其行政才能著称，其成员哈立德·海雷丁（绰号“Hayreddin”）作为高效的行政官，代表了这一时期帝国官僚体系专业化进程的开端。他的任命与否，反映了早期奥斯曼苏丹在平衡新兴军事贵族（加齐）与传统宗教权威（乌理玛）之间权力的微妙抉择。

### 完整事件代码
```pdx
flavor_tur.38 = {
	type = country_event
	title = flavor_tur.38.title
	desc = flavor_tur.38.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1360.1.1
		to = 1390.1.1
		monthly_chance = 2
	}

	historical_info = flavor_tur.38.historical_info

	trigger = {
		culture = culture:turkish_culture
		location:iznik = {
			owner = root
			any_pop = {
				culture = culture:turkish_culture
			}
		}
	}

	immediate = {
		create_named_dynasty = candarli_dynasty

		create_character = {
			first_name = name_khalil
			nickname = Hayreddin
			adm = { 33 100 }
			dip = { 33 100 }
			mil = { 33 100 }
			estate = estate_type:nobles_estate
			culture = culture:turkish_culture
			birth_date = 1330
			birth_location = location:iznik
			dynasty = dynasty:candarli_dynasty
			save_scope_as = advisor_character
			add_trait = trait:efficient_administrator
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_tur.38.a
		historical_option = yes

		scope:advisor_character = { move_country = root }

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_extreme_penalty }

	}
	option = {
		name = flavor_tur.38.b

		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_right }
		hidden_effect = { kill_character_silently = scope:advisor_character }
	}
}
```