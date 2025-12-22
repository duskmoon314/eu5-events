## [flavor_pap.1300] 耶稣会抵达日本

**时间范围**：1535.1.1 - 1800.1.1（每月 2% 概率）

**触发条件**：
- 已发现京都（`location:kyoto`）。
- 京都的拥有者拥有至少一个港口。
- 已解锁全球法律“耶稣会”（`society_of_jesus`）。

**关键效果**：
- **选项 A**：京都的拥有者将静默触发事件 `flavor_pap.1301`。

**背景介绍**：
此事件模拟了耶稣会传教士在16世纪中叶抵达日本的历史进程。在葡萄牙商人开辟了通往日本的航线后，以方济各·沙勿略为代表的耶稣会士紧随其后，于1549年登陆鹿儿岛，开启了天主教在日本的传播。该事件的发生，标志着欧洲宗教势力开始系统地介入日本社会，对后续的“切支丹大名”（天主教大名）兴起、南蛮贸易以及最终导致禁教的宗教冲突埋下了伏笔。

**完整事件代码**：
```pdx
flavor_pap.1300 = {
	type = country_event
	title = flavor_pap.1300.title
	desc = flavor_pap.1300.desc
	fire_only_once = yes
	dynamic_historical_event = {
		tag = PAP
		from = 1535.1.1
		to = 1800.1.1
		monthly_chance = 2
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		location:kyoto.owner = {
			random_owned_location = {
				limit = {
					is_port = yes
				}
				province_definition = {
					save_scope_as = target_province
				}
			}
		}
	}

	trigger = {
		has_discovered = location:kyoto
		location:kyoto.owner = {
			has_ports = yes
		}
		has_unlocked_global_law_trigger = { type = society_of_jesus }
	}

	option = {
		name = flavor_pap.1300.a

		location:kyoto.owner = {
			trigger_event_silently = flavor_pap.1301
		}
	}
}
```