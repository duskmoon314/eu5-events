## [flavor_nap.117] 阿尔巴尼亚人逃亡

### 时间范围
- **事件窗口**：1337.1.1 - 1500.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- 事件国家宗教为 **天主教**。
- 存在任意一个宗教属于 **穆斯林组** 的国家，完全控制 **都拉斯省**。
- **都拉斯省** 内至少有一个地块的主流宗教为 **天主教**。

### 关键效果
**选项 A (历史选项)**
- 为 **NAP** 控制的以下地区省份添加移民流：
  - **巴西利卡塔地区** 所有省份
  - **卡皮塔纳塔省**
  - **莫利塞省**
- 移民流详情：
  - 来源省份：**阿尔巴尼亚省**
  - 目标省份：上述符合条件的省份
  - 文化：**阿尔巴尼亚文化**
  - 宗教：**天主教**
  - 人口类型：**农民**
  - 人口比例：**0.1**
  - 持续时间：**120个月**

**选项 B**
- 对 **PAP** 国家添加 **轻微不满** 的舆论修正。

### 背景介绍
在14至15世纪奥斯曼帝国向巴尔干半岛扩张的背景下，许多信仰天主教的阿尔巴尼亚人为了躲避穆斯林统治者的控制和宗教压迫，开始大规模向外迁徙。意大利南部的那不勒斯王国（NAP）及其控制下的地区，因其天主教信仰和地理上的接近，成为这些难民的主要目的地之一。这一移民潮深刻地影响了南意大利部分地区的人口结构和文化面貌。

### 完整事件代码
```txt
flavor_nap.117 = { #Albanians flee
	type = country_event

	title = flavor_nap.117.title
	desc = flavor_nap.117.desc

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		tag = TWS
		from = 1337.1.1
		to = 1500.1.1
		monthly_chance = 10
	}

	trigger = {
		religion = religion:catholic

		any_country = {
			religion.group = religion_group:muslim
			own_entire_province = location:durres.province_definition
		}
		location:durres.province_definition = {
			 any_location_in_province_definition = { dominant_religion = religion:catholic }
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:peasants_estate }
	}

	option = {
		name = flavor_nap.117.a

		historical_option = yes

		every_province = {
			limit = {
				OR = {
					area = area:basilicata_area
					province_definition = province_definition:capitanata_province
					province_definition = province_definition:molise_province
				}

				c:NAP = {
					own_entire_province = prev.province_definition
				}

			}

			add_migration = {
				owner = prev
				from = province_definition:albania_province
				to = province_definition
				culture = culture:albanian
				religion = religion:catholic
				type = pop_type:peasants
				amount = 0.1
				months = 120
			}

		}
	}

	option = {
		name = flavor_nap.117.b

		add_opinion = { target = c:PAP modifier = opinion_mildly_displeased }

	}
}
```