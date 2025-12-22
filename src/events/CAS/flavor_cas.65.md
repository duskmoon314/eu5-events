## [flavor_cas.65] 卡斯蒂利亚军团

### 时间范围
1340年1月1日 - 1350年1月1日，每月 1% 概率触发

### 触发条件
- 国家处于和平状态 (`at_war = no`)
- 国家拥有统治者 (`has_ruler = yes`)
- 国家拥有特权 `estate_privilege:cas_caballeros_villanos`

### 关键效果
**选项 A (历史选项)**
- 名称：`flavor_cas.65.a`
- 移除特权 `estate_privilege:cas_caballeros_villanos`
- 授予特权 `estate_privilege:cas_regimiento`
- 增加少量稳定度惩罚 (`add_stability = stability_mild_penalty`)

**选项 B**
- 名称：`flavor_cas.65.b`
- 增加少量稳定度奖励 (`add_stability = stability_mild_bonus`)

### 背景介绍
在14世纪中叶，卡斯蒂利亚王国正处于巩固和扩张的关键时期。随着收复失地运动的推进，传统的“乡绅骑士”特权体系逐渐显现出局限性，难以满足王国对更高效、更专业军事组织的需求。这一时期，卡斯蒂利亚王室开始着手进行军事改革，旨在建立一支更正规、更受中央控制的常备军，以取代依赖地方贵族和乡绅的旧式民兵体系。这一改革标志着卡斯蒂利亚军事力量向更现代化、更集权化的方向转变。

### 完整事件代码
```plaintext
flavor_cas.65 = { #The Regimiento
	type = country_event
	title = flavor_cas.65.title
	desc = flavor_cas.65.desc
	image = "gfx/interface/illustrations/units/army_cavalry.dds"

	fire_only_once = yes

	historical_info = flavor_cas.65.historical_info

	dynamic_historical_event = {
		tag = CAS
		from = 1340.1.1
		to = 1350.1.1
		monthly_chance = 1
	}

	trigger = {
		at_war = no
		has_ruler = yes
		has_estate_privilege = estate_privilege:cas_caballeros_villanos
	}

	immediate = {
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_cas.65.a
		historical_option = yes
		revoke_estate_privilege = estate_privilege:cas_caballeros_villanos
		grant_estate_privilege = estate_privilege:cas_regimiento
		add_stability = stability_mild_penalty
	}

	option = {
		name = flavor_cas.65.b
		add_stability = stability_mild_bonus
	}
}
```