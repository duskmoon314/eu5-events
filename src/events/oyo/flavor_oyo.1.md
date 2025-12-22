## flavor_oyo.1 奥约骑兵改革

### 时间范围
**1337.4.1 - 1821.1.1**（每月 3% 概率触发）

### 触发条件
- 国家已接纳 **“长矛与火枪”** 制度。

### 关键效果
- **选项 A** (`flavor_oyo.1.a`)：
  - 解锁单位类型 **`a_esho_cavalry_oyo`**（奥约埃绍骑兵）。

- **选项 B** (`flavor_oyo.1.b`)：
  - 获得 **`army_tradition_mild_bonus`**（陆军传统小幅增益）。

### 背景介绍
在奥约帝国（Oyo Empire）的历史进程中，随着“长矛与火枪”军事制度在西非地区的传播与采纳，帝国面临着军事组织现代化的关键抉择。这一时期，奥约的统治者需要决定是重点发展具有本地特色的精锐骑兵部队，还是通过加强整体陆军传统来提升军队的综合战斗力。该事件反映了奥约帝国在接触新的军事技术后，对其武装力量进行改革与调整的历史节点。

### 完整事件代码
```pdx
flavor_oyo.1 = {
	type = country_event
	title = flavor_oyo.1.title
	desc = flavor_oyo.1.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = OYO
		from = 1337.4.1
		to = 1821.1.1
		monthly_chance = 3
	}

	trigger = {
		has_embraced_institution = institution:pike_and_shot
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		ruler_or_regent ?= {
			save_scope_as = target_character
		}	
	}

	option = {
		name = flavor_oyo.1.a
		
        unlock_unit_effect = { type = a_esho_cavalry_oyo }
	}

	option = {
		name = flavor_oyo.1.b
		
		add_army_tradition = army_tradition_mild_bonus
	}
}
```