## [flavor_chi.90] 陈祖义流亡海外

### 时间范围
- **事件窗口**：1400.1.1 - 1420.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- **目标国家条件**：国家 `PLB` 必须：
  - 由 AI 控制
  - 拥有港口
- **国际组织条件**：国际组织 `middle_kingdom` 必须：
  - 其领导者国家为事件触发国（`root`）
  - 已启用政策 `haijin_policy`（海禁政策）

### 关键效果
- **选项名称**：`flavor_chi.90.a`
- **核心操作**：
  1. 将创建的角色 `陈祖义` 迁移至目标国家 `PLB`
  2. 在目标国家 `PLB` 中非静默触发后续事件 `flavor_chi.91`

### 背景介绍
此事件模拟了明朝初期海禁政策背景下，中国沿海人物流亡海外的历史情境。陈祖义作为虚构或历史原型人物，在明朝实行严格海禁期间，因各种原因选择或被迫离开故土，前往海外（以拥有港口的 `PLB` 国为代表）寻求生计或发展，反映了当时东南沿海民间与官方海洋政策之间的张力与人口流动现象。

### 完整事件代码
```pdx
flavor_chi.90 = {
	type = country_event
	title = flavor_chi.90.title
	desc = flavor_chi.90.desc

	trigger = {
		c:PLB ?= {
			is_ai = yes
			has_ports = yes
		}

		international_organization:middle_kingdom ?= {
			leader_country = root
			international_organization_has_policy = policy:haijin_policy
		}
	}

	fire_only_once = yes
	dynamic_historical_event = {
		tag = CHI
		from = 1400.1.1
		to = 1420.1.1
		monthly_chance = 10
	}

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }

		create_character = {
			estate = estate_type:burghers_estate
			first_name = name_zu.name_yi42
			last_name = name_chen
			birth_location = location:guangzhou
			birth_date = 1375.1.1 # Unknown
			script = chi_chen_zuyi
			save_scope_as = target_character
		}

		save_scope_as = from

		c:PLB = {
			save_scope_as = target_country
		}
	}

	option = {
		name = flavor_chi.90.a

		scope:target_character = {
			move_country = scope:target_country
		}
		scope:target_country = {
			trigger_event_non_silently = flavor_chi.91
		}
	}
}
```