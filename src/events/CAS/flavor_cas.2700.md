## [flavor_cas.2700] 殖民叛乱（基于图帕克·阿马鲁二世事件链）

### 时间范围
- 事件仅触发一次（`fire_only_once = yes`）
- 无具体起止日期限制，满足触发条件后即可发生

### 触发条件
- 国家拥有政府改革：`intendancy_system`（监政官制度）
- 国家是附庸类型：`colonial_nation`（殖民领）
- 首都位于地区：`andes_region`（安第斯地区）

### 关键效果
**选项 A**
- 名称：`flavor_cas.2700.a`
- 效果：
  - 增加政府权力：`government_power_severe_penalty`（严重惩罚）
  - 增加稳定度：`stability_severe_penalty`（严重惩罚）
  - 增加独立倾向：`liberty_desire_mild_minus`（轻微减少）
  - 设置变量：`spa_enable_peruvian_rebellion`

**选项 B**
- 名称：`flavor_cas.2700.b`
- 效果：
  - 增加政府权力：`government_power_severe_bonus`（严重奖励）
  - 移除政府改革：`intendancy_system`（监政官制度）
  - 增加独立倾向：`liberty_desire_extreme_plus`（极端增加）

### 背景介绍
该事件模拟了西班牙殖民统治下安第斯地区（特别是秘鲁）的殖民领叛乱，其设计灵感来源于历史上著名的图帕克·阿马鲁二世起义。18世纪末，在监政官制度（intendancy system）的管理下，殖民地对西班牙的统治日益不满，沉重的税收和压迫性政策最终引发了大规模的原住民起义。事件反映了殖民领与宗主国之间的紧张关系，以及改革或镇压两种不同应对策略可能带来的政治后果。

### 完整事件代码
```txt
flavor_cas.2700 = { #Colonial Rebellion based on Tupac Amaru II event Chain
	fire_only_once = yes
	type = country_event
	title = flavor_cas.2700.title
	desc = flavor_cas.2700.desc
	image = "gfx/interface/illustrations/disaster/aspiration_for_liberty.dds"
	
	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:peasants
  background = pop_type:peasants }
		overlord = { save_scope_as = overlord_country }
	}

	trigger = {
		has_reform = government_reform:intendancy_system
		is_subject_type = colonial_nation
		capital ?= { region = region:andes_region }
	}

	option = {
		name = flavor_cas.2700.a
		add_government_power = government_power_severe_penalty
		add_stability = stability_severe_penalty
		add_liberty_desire = liberty_desire_mild_minus
		set_variable = spa_enable_peruvian_rebellion
	}

	option = {
		name = flavor_cas.2700.b
		add_government_power = government_power_severe_bonus
		remove_reform = government_reform:intendancy_system
		add_liberty_desire = liberty_desire_extreme_plus
	}
}
```