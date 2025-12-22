## [flavor_tur.1005] 斯坎德培投奔敌国

### 时间范围
**1390.1.1 - 1450.1.1**（每月 3% 概率）

### 触发条件
- 国家拥有至少一个宿敌。
- 名为 `skanderbeg_kastrioti` 的角色存活，且其拥有者为事件触发国。

### 关键效果
- **选项**：`flavor_tur.1005.a`
- **效果**：
  1.  将角色 `skanderbeg_kastrioti` 转移至声望最高的宿敌国家。
  2.  在该宿敌国家中，静默触发事件 `flavor_tur.1006`。

### 背景介绍
此事件模拟了奥斯曼帝国（TUR）统治下的阿尔巴尼亚贵族斯坎德培（Skanderbeg）在特定历史时期内，可能转而投靠奥斯曼帝国宿敌的情况。斯坎德培以其卓越的军事才能和领导力闻名，他的忠诚归属将对地区力量平衡产生重要影响。事件设定在1390年至1450年间，反映了这一时期巴尔干地区复杂的政治与军事博弈。

### 完整事件代码
```pdx
flavor_tur.1005 = {
	type = country_event
	title = flavor_tur.1005.title
	desc = flavor_tur.1005.desc

	dynamic_historical_event = {
		tag = TUR
		from = 1390.1.1
		to = 1450.1.1
		monthly_chance = 3
	}
	fire_only_once = yes

	trigger = {
		any_rival = {
			count > 0
		}
		character:skanderbeg_kastrioti ?= {
			is_alive = yes
			owner ?= root
		}
	}

	immediate = {
		ordered_known_country = {
			order_by = prestige
			limit = {
				is_rival_of = root
			}
			position = 0
			save_scope_as = target_country
		}

		character:skanderbeg_kastrioti = {
			save_scope_as = target_character
		}

		save_scope_as = target_country2
	}

	option = {
		name = flavor_tur.1005.a

		scope:target_character = {
			move_country = scope:target_country
		}

		scope:target_country = {
			trigger_event_silently = flavor_tur.1006
		}
	}
}
```