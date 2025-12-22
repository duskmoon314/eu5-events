## [flavor_dan.55] 克里斯蒂安堡宫

### 时间范围
1785.1.1 - 1820.1.1  
每月 10% 概率触发

### 触发条件
- 角色 `dan_hasen_script` 存活
- 拥有地区 `kobenhavn`
- 政府类型为君主制

### 关键效果
**选项 A**（历史选项）
- 减少 12 金币
- 角色 `frederik_hansen` 艺术家技能增加 0.03
- 在地区 `kobenhavn` 创建艺术品：
  - 品质：80
  - 艺术家：`frederik_hansen`
  - 类型：宫殿
  - 标识：`christiansborg_palace`

**选项 B**
- 增加少量威望惩罚

### 背景介绍
克里斯蒂安堡宫是位于哥本哈根的一座重要宫殿，历史上曾多次作为丹麦王室的居所和政府所在地。在18世纪末至19世纪初，丹麦君主国考虑对其宫殿进行艺术性修缮或扩建，以彰显王权与国家的文化实力。此事件反映了这一时期丹麦王室在建筑与艺术上的投入，以及相关决策对国家财政和艺术家发展的影响。

### 完整事件代码
```txt
flavor_dan.55 = { #Christiansborg Palace
	type = country_event
	title = flavor_dan.55.title
	desc = flavor_dan.55.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = DAN
		from = 1785.1.1
		to = 1820.1.1
		monthly_chance = 10
	}

	immediate = {
		location:kobenhavn = {
		save_scope_as = target_location
		}
		character:dan_hasen_script ?= { save_scope_as = frederik_hansen }
	}

	trigger = {
		character:dan_hasen_script ?= { is_alive = yes }
		owns = location:kobenhavn
		government_type = government_type:monarchy
	}

	option = {
		name = flavor_dan.55.a
		historical_option = yes
		change_gold_effect = { scale = -12 }
		scope:frederik_hansen ?= {
			add_artist_skill = 0.03
		}
		location:kobenhavn = {
			create_art = {
				quality = 80
				artist = scope:frederik_hansen
				type = work_of_art_type:palace
				key = christiansborg_palace
			}
		}
	}

	option = {
		name = flavor_dan.55.b
		add_prestige = prestige_mild_penalty
	}
}
```