## [flavor_kni.7] 莫雷亚编年史

**时间范围**：1380.1.1 - 1400.1.1（每月 10% 概率触发）

**触发条件**：
- 事件仅对标签为 `KNI` 的国家触发一次。
- 触发时间必须在 1380年1月1日至1400年1月1日之间。

**关键效果**：
- **选项 A (flavor_kni.7.a) [历史选项]**：
  - 减少相当于6个月收入的金钱。
  - 获得少量威望。
  - 在首都创建一件名为 `chronicle_of_morea` 的编年史艺术品，其品质在50至75之间。
- **选项 B (flavor_kni.7.b)**：
  - 如果当前有统治者，则为其增加5点行政能力。

**背景介绍**：
该事件反映了医院骑士团（KNI）在14世纪末于其领地（如莫雷亚）进行历史记录或文化建设的可能活动。编年史的创作旨在巩固统治合法性、记录功绩并提升文化声望，但需要投入相当的资源。另一个选项则暗示将资源用于提升统治者的行政能力，以应对更直接的治理挑战。

**完整事件代码**：
```pdx
flavor_kni.7 = {
	type = country_event
	title = flavor_kni.7.title
	desc = flavor_kni.7.desc
	fire_only_once = yes
	
	dynamic_historical_event = {
		tag = KNI
		from = 1380.1.1
		to = 1400.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_kni.7.a

		historical_option = yes

		change_gold_effect = { scale = -6 }
		add_prestige = prestige_mild_bonus
		capital = {
			create_art = {
				quality = { 50 75 }
				type = work_of_art_type:chronicle
				key = chronicle_of_morea
			}
		}
	}

	option = {
		name = flavor_kni.7.b

		ruler ?= {
			add_adm = 5
		}
	}
}
```