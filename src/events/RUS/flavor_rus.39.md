## flavor_rus.39 费奥多尔·拜科夫出使东方

### 时间范围
**1632年1月1日 - 1662年1月1日**
- 触发概率：每月 5%

### 触发条件
事件仅在满足以下所有条件时可能发生：
1.  国家社会价值观中的 **“外向 vs 内向”** 数值小于 10。
2.  存在一个已知国家，其首都位于 **东南亚** 或 **东亚** 次大陆。
3.  省份 **莫斯科** 的所有者和控制者均为本国。

### 关键效果
事件触发后，会立即创建一位名为 **费奥多尔·拜科夫** 的人物，其属性如下：
- **行政 (ADM):** 26
- **外交 (DIP):** 68
- **军事 (MIL):** 20
- **出生日期:** 1612年1月1日
- **出生地:** 莫斯科
- **所属阶层:** 贵族阶层

随后，玩家需从以下选项中选择其一：

- **选项 A (flavor_rus.39.a)**
  - **（历史选项）**
  - 效果：费奥多尔·拜科夫加入本国。

- **选项 B (flavor_rus.39.b)**
  - 效果：
    1.  费奥多尔·拜科夫加入本国。
    2.  拜科夫获得一个持续至多1年的负面特质（拒绝在内阁任职）。
    3.  国家社会价值观略微向 **“开放”** 方向偏移。

- **选项 C (flavor_rus.39.c)**
  - 效果：
    1.  国家获得少量 **威望**。
    2.  （隐藏效果）费奥多尔·拜科夫被秘密处决。

### 背景介绍
此事件模拟了17世纪中叶俄罗斯帝国向东方的探索与外交尝试。费奥多尔·拜科夫是一位真实存在的俄国使节，他于1654-1658年间奉沙皇阿列克谢·米哈伊洛维奇之命出使中国（清朝），旨在建立直接的贸易与外交关系。他的旅程穿越了西伯利亚和蒙古，是早期俄中直接接触的重要历史事件之一。游戏中的事件反映了俄罗斯在初步稳固西方和南方边界后，开始将目光投向遥远的东方，寻求新的贸易伙伴和影响力的历史进程。

### 完整事件代码
```pdx
flavor_rus.39 = {
	type = country_event
	title = flavor_rus.39.title
	desc = flavor_rus.39.desc
	image = "gfx/interface/illustrations/government/diplomacy_illustration.dds"

	fire_only_once = yes
	dynamic_historical_event = {
		tag = RUS
		from = 1632.1.1
		to = 1662.1.1
		monthly_chance = 5
	}

	trigger = {

		societal_value:outward_vs_inward < 10

		any_known_country = {
			capital = {
				OR = {
					sub_continent = sub_continent:south_east_asia
					sub_continent = sub_continent:east_asia
				}
			}
		}

		location:moscow = {
			owner = root
			controller = root
		}
	}

	immediate = {

		capital = {
			save_scope_as = target_location
		}

		create_character = {
			first_name = name_theodore
			last_name = Baikov
			estate = estate_type:nobles_estate
			adm = 26
			dip = 68
			mil = 20
			birth_date = 1612.1.1
			birth_location = location:moscow
			save_scope_as = fyodor_baikov
			script = rus_fyodor_baikov
			create_in_limbo = yes
		}
		#event_illustration_estate_background_effect = { background = estate_type:crown_estate } #country_room = CHI
	}

	option = {
		name = flavor_rus.39.a
		historical_option = yes

		scope:fyodor_baikov = { move_country = root }
		custom_tooltip = flavor_rus.39.tt2
	}

	option = {
		name = flavor_rus.39.b

		scope:fyodor_baikov = {
			move_country = root
			add_character_modifier = {
				modifier = refuses_to_serve_in_cabinet
				years = -1
				mode = add_and_extend
			}
		}

		nudge_towards_openness = yes

		custom_tooltip = flavor_rus.39.tt3

	}

	option = {
		name = flavor_rus.39.c

		add_prestige = prestige_mild_bonus

		hidden_effect = { kill_character_silently = scope:fyodor_baikov }

	}

	historical_info = flavor_rus.39.historical_info

}
```