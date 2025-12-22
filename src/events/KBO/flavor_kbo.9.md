## [flavor_kbo.9] 穿越萨赫勒的贸易

**时间范围**：1350.1.1 - 1420.12.30，每月 1% 概率触发

**触发条件**：
- 国家拥有阿加德姆（agadem）地区。
- 同时拥有以下任一地区：
  - 米尔（mir_loc）
  - 加鲁马莱（garoumale）
  - 恩吉格米（nguigmi）
- 国家未处于战争状态。

**关键效果**：
- **选项 A (flavor_kbo.9.a)**：
  - 在恩吉米（njimi）市场，为国家 KBO 添加一个为期 24 个月的“商人力量轻度增益”（merchant_power_mild_bonus），效果标识为“kanem_presence_key”。
- **选项 B (flavor_kbo.9.b)**：
  - 为市民阶层（burghers_estate）添加“阶层满意度轻度增益”（estate_satisfaction_mild_bonus）。

**背景介绍**：
该事件反映了14至15世纪早期，以卡涅姆-博尔努（KBO）为代表的中非萨赫勒地区政权，通过控制阿加德姆等关键绿洲和贸易节点，发展与北非（如穿越撒哈拉的商路）及周边地区的长途贸易。控制这些战略地点不仅能带来直接的商业利润（选项A），也能通过满足掌控贸易的城市精英（市民阶层）来巩固国内统治（选项B），体现了萨赫勒地带王国利用地理优势参与跨区域经济网络的历史进程。

**完整事件代码**：
```pdx
flavor_kbo.9 = { #Trade Through the Sahel
	type = country_event
	title = flavor_kbo.9.title
	desc = flavor_kbo.9.desc 

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	fire_only_once = yes
	dynamic_historical_event = {
		tag = KBO
		from = 1350.1.1
		to = 1420.12.30
		monthly_chance = 1
	}	

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		owns = location:agadem
		OR = {
			owns = location:mir_loc
			owns = location:garoumale
			owns = location:nguigmi
		}
		at_war = no 
	}

	option = {
		name = flavor_kbo.9.a 

		location:njimi = {
			market = {
				add_merchant_power = {
					country = c:KBO
					power = merchant_power_mild_bonus
					months = 24
					key = kanem_presence_key
				}
			}
		}
	}

	option = {
		name = flavor_kbo.9.b

		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
	}
}
```