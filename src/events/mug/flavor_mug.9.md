## [flavor_mug.9] 莫卧儿帝国迪万改革

### 时间范围
1550.1.1 - 1821.1.1（每月 2% 概率）

### 触发条件
- 国家宗教属于穆斯林宗教组
- 统治者或摄政拥有“宽容”特质
- 尚未采用政府改革“莫卧儿迪万”

### 关键效果
**选项 A**
- 移除一个已存在的重大政府改革（如果存在）
- 采用政府改革“莫卧儿迪万”
- 获得少量稳定性加成

**选项 B**
- 为当前统治者或摄政增加 10 行政、10 外交、10 军事点数

### 背景介绍
此事件反映了莫卧儿帝国在阿克巴大帝及其后继者统治时期，为整合庞大帝国内多元文化与宗教群体所进行的制度化尝试。通过建立“迪万”中央行政体系，帝国试图在保持伊斯兰统治框架的同时，吸纳印度本土治理传统，以稳定税基、缓和宗教矛盾。选项代表了统治者面对传统贵族势力与行政效率之间的经典抉择：是推行激进的中央集权改革，还是通过提升个人能力来维持现有平衡。

### 完整事件代码
```pdx
flavor_mug.9 = {
	type = country_event
	title = flavor_mug.9.title
	desc = flavor_mug.9.desc

	dynamic_historical_event = {
		tag = MUG
		from = 1550.1.1
		to = 1821.1.1
		monthly_chance = 2
	}

	fire_only_once = yes

	illustration_tags = {
		10 = interior
		10 = regular
	}

	trigger = {
		religion.group = religion_group:muslim
		ruler_or_regent ?= {
			has_trait = tolerant
		}
		NOT = {
			has_reform = government_reform:mug_mughal_diwan
		}
	}

	immediate = {
		event_illustration_peasants_foreign_religion_pop_type_effect = yes

		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		if = {
			limit = {
				any_current_reforms = {
					is_major_reform = yes
				}
			}
			random_current_reforms = {
				limit = {
					is_major_reform = yes
				}
				save_scope_as = target_government_reform
			}
		}
	}

	option = {
		name = flavor_mug.9.a

		if = {
			limit = {
				exists = scope:target_government_reform
			}
			remove_reform = scope:target_government_reform
		}

		add_reform = government_reform:mug_mughal_diwan

		add_stability = stability_mild_bonus
	}

	option = {
		name = flavor_mug.9.b

		scope:target_character ?= {
			add_adm = 10
			add_dip = 10
			add_mil = 10
		}
	}
}
```