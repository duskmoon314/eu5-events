## [flavor_mam.69] 马穆鲁克政府继承危机

### 时间范围
- **触发时间范围**：无明确起止日期（`from`/`to` 未定义）
- **触发概率**：无明确 `monthly_chance` 定义

### 触发条件
- 国家改革：必须采用 **马穆鲁克政府** 改革（`has_reform = government_reform:mamluk_government`）
- 正统性：国家正统性 **≤ 40**（`legitimacy <= 40`）
- 首都控制：首都必须由本国控制（`capital ?= { controller ?= root }`）
- 继承人：必须拥有继承人（`has_heir = yes`）

### 关键效果
**选项 A：`flavor_mam.69.a`**
- 增加 **轻微的正统性**（`add_legitimacy = legitimacy_mild_bonus`）
- 增加 **极端的稳定度惩罚**（`add_stability = stability_extreme_penalty`）
- 将新创建的 **目标人物** 永久监禁（`imprison_character_effect = { years = -1 }`）

**选项 B：`flavor_mam.69.b`**
- 增加 **极端的稳定度惩罚**（`add_stability = stability_extreme_penalty`）
- 杀死 **当前统治者或摄政的继承人**（`kill_character = scope:target_character2`）

### 背景介绍
该事件模拟了马穆鲁克苏丹国在正统性低落时可能面临的继承危机。当苏丹权威削弱、首都局势不稳且存在合法继承人的情况下，宫廷内部可能出现强有力的军事或政治人物（新创建的目标人物）挑战现有统治秩序。统治者面临两难选择：要么监禁潜在竞争者以巩固自身合法性，但需承受严重的稳定度打击；要么采取更极端的手段清除直接威胁（现任统治者或摄政的继承人），同样会引发剧烈的政治动荡。

### 完整事件代码
```pdx
flavor_mam.69 = {
	type = country_event
	title = flavor_mam.69.title
	desc = flavor_mam.69.desc
	image = "gfx/interface/illustrations/government/throne_rooms/throne_room_syrian.dds"

	trigger = {
		has_reform = government_reform:mamluk_government
		legitimacy <= 40
		capital ?= {
			controller ?= root
		}
		has_heir = yes
	}

	immediate = {
		create_character = {
			culture = root.culture
			religion = root.religion
			min_age = 30
			adm = {
				50
				70
			}
			dip = {
				40
				60
			}
			mil = {
				60
				80
			}
			save_scope_as = target_character
		}
		ruler_or_heir_if_regent ?= {
			save_scope_as = target_character2
		}
	}

	option = {
		name = flavor_mam.69.a
		add_legitimacy = legitimacy_mild_bonus
		add_stability = stability_extreme_penalty
		scope:target_character = {
			imprison_character_effect = {
				years = -1
			}
		}
	}

	option = {
		name = flavor_mam.69.b
		add_stability = stability_extreme_penalty
		kill_character = scope:target_character2
	}
}
```