## flavor_eng.110 约克家族联姻

### 时间范围
**1460.1.1 - 1480.1.1**，在此期间每月有 **10%** 的概率触发。

### 触发条件
- 国家必须拥有君主。
- 约克王朝 (`dynasty:york_dynasty`) 必须存在。
- 当前君主必须满足以下所有条件：
  - 属于约克王朝。
  - 是成年人。
  - 性别为男性。
  - 未婚。

### 关键效果
**选项 A (历史选项)**
- **名称**: `flavor_eng.110.a`
- **效果**:
  - 君主与伊丽莎白·伍德维尔 (`scope:elizabeth_woodville`) 结婚。
  - 君主外交能力 (`add_dip`) 增加 10 点。
  - 贵族阶层 (`estate_type:nobles_estate`) 满意度大幅下降 (`estate_satisfaction_severe_penalty`)。
  - 农民阶层 (`estate_type:peasants_estate`) 满意度大幅下降 (`estate_satisfaction_severe_penalty`)。
  - 显示自定义提示 `flavor_eng.110.tt1` 和 `flavor_eng.110.tt2`。

**选项 B**
- **名称**: `flavor_eng.110.b`
- **效果**:
  - 君主行政能力 (`add_adm`) 减少 10 点。
  - 贵族阶层 (`estate_type:nobles_estate`) 满意度大幅提升 (`estate_satisfaction_severe_bonus`)。
  - 农民阶层 (`estate_type:peasants_estate`) 满意度大幅提升 (`estate_satisfaction_severe_bonus`)。
  - 显示自定义提示 `flavor_eng.110.tt1` 和 `flavor_eng.110.tt3`。

### 背景介绍
此事件模拟了英格兰玫瑰战争期间，约克家族君主面临的一次关键政治联姻。伊丽莎白·伍德维尔是兰开斯特阵营一位骑士的遗孀，她与约克家族国王爱德华四世的秘密婚姻在当时引起了巨大争议。这场婚姻打破了王室联姻的常规，因其配偶出身相对较低且来自敌对阵营，激怒了部分贵族，但也巩固了国王的个人权威，是约克王朝统治时期一个充满戏剧性的转折点。

### 事件代码
```pdx
flavor_eng.110 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.110.title
	desc = flavor_eng.110.desc

	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1460.1.1
		to = 1480.1.1
		monthly_chance = 10
	}

	trigger = {

		has_ruler = yes
		exists = dynasty:york_dynasty
		ruler = {
			dynasty ?= dynasty:york_dynasty
			is_adult = yes
			is_female = no
			is_married = no
		}

	}
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		create_character = {	
			first_name = name_elizabeth
			last_name = Woodville
			estate = estate_type:nobles_estate
			adm = 25
			dip = 80
			mil = 10
			fertility = 100
			female = yes
			dynasty = dynasty:york_dynasty
			religion = religion:catholic
			birth_date = 1437.1.1
			birth_location = location:northampton
			save_scope_as = elizabeth_woodville
			script = eng_elizabeth_woodville
		}

		root = { save_scope_as = target_root_country }

	}

	option = {
		historical_option = yes
		name = flavor_eng.110.a

		ruler = {
			marry_character = scope:elizabeth_woodville
			add_dip = 10
		}

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_penalty }

		custom_tooltip = flavor_eng.110.tt1
		custom_tooltip = flavor_eng.110.tt2

	}

	option = {
		name = flavor_eng.110.b

		ruler = { add_adm = -10 }

		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_bonus }

		add_estate_satisfaction = { type = estate_type:peasants_estate value = estate_satisfaction_severe_bonus }

		custom_tooltip = flavor_eng.110.tt1
		custom_tooltip = flavor_eng.110.tt3

	}

	historical_info = flavor_eng.110.historical_info

}
```