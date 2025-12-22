## flavor_hab.97 玛丽安娜·马丁内斯登场

### 时间范围
**1775.1.1 - 1795.1.1**，每月 **1%** 概率触发。

### 触发条件
- 事件仅对标签为 **HAB**（奥地利）的国家触发。
- 事件在游戏时间 **1775年1月1日** 至 **1795年1月1日** 之间，每月有1%的概率被动态历史系统选中并触发。
- 此事件 **仅能触发一次**。

### 关键效果
事件触发后，会立即创建一位名为 **玛丽安娜·马丁内斯** 的女性角色。她出生于1744年5月4日，出生地为维也纳，属于市民阶层，文化为多瑙巴伐利亚文化。她的能力值为：行政 20-70，外交 20-70，军事 10-20。她是一位 **作曲家**，艺术技能为 0.75。

随后，玩家有两个选项：
1.  **选项 A**：将玛丽安娜·马丁内斯招募至本国。
2.  **选项 B**：获得少量威望加成（`prestige_weak_bonus`），并 **秘密地处决** 该角色。

### 背景介绍
玛丽安娜·马丁内斯（Marianna Martines，1744-1812）是一位出生于维也纳的作曲家、歌唱家和键盘乐器演奏家。她出身于一个与音乐界联系密切的家庭，师从于著名作曲家尼古拉·波尔波拉，并与年幼的约瑟夫·海顿和沃尔夫冈·阿马德乌斯·莫扎特有过交集。她创作了包括弥撒曲、经文歌、康塔塔在内的众多作品，是18世纪少数几位作品得以出版并受到认可的女性作曲家之一。此事件模拟了这位才华横溢的音乐家在奥地利宫廷或社会生活中可能登场的历史情境。

### 完整事件代码
```pdx
flavor_hab.97 = { #Marianna Martines
	type = country_event
	title = flavor_hab.97.title
	desc = flavor_hab.97.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = HAB
		from = 1775.1.1
		to = 1795.1.1
		monthly_chance = 1
	}

	immediate = {
		create_character = {
			first_name = name_marianne
			last_name = Martines
			birth_date = 1744.5.4
			birth_location = location:vienna
			estate = estate_type:burghers_estate
			female = yes
			adm = { 20 70 }
			dip = { 20 70 }
			mil = { 10 20 }
			culture = culture:danube_bavarian
			save_scope_as = target_character
			create_in_limbo = yes
			artist = composer
			artist_skill = 0.75
		}
	}

	option = {
		name = flavor_hab.97.a
		scope:target_character = {
			move_country = root
		}
	}

	option = {
		name = flavor_hab.97.b
		add_prestige = prestige_weak_bonus
		hidden_effect = {
   			kill_character_silently = scope:target_character
  		}
	}
}
```