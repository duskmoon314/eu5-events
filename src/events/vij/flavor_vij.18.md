## [flavor_vij.18] 维贾亚纳加尔城的命运

**时间范围**：无明确起止日期（`fire_only_once = yes`，仅触发一次）

**触发概率**：无周期性概率（一次性事件）

**触发条件**：
- 国家宗教 **不是** 印度教 (`religion != religion:hindu`)
- 国家 **拥有** 维贾亚纳加尔地区 (`owns = location:vijayanagar`)
- 维贾亚纳加尔地区满足：
  - 地区等级为 **城市** (`location_rank = location_rank:city`)
  - 拥有建筑 **胜利之城** (`has_building = building_type:city_of_victory`)

**关键效果**：

**选项 A：`flavor_vij.18.a`**
- **维贾亚纳加尔地区**：
  - 摧毁建筑 **胜利之城** (`destroy_building = "building(building_type:city_of_victory|owner)"`)
  - 繁荣度遭受 **终极惩罚** (`change_prosperity = prosperity_ultimate_penalty`)
  - 发展度遭受 **极端惩罚** (`change_development = development_extreme_penalty`)
- **国家**：
  - 获得金币，金额为 **目标地区发展度 × 50** (`add_gold = { value = scope:target_location.development multiply = 50 }`)
- **目标地区**：
  - 添加地区修正 **preserved_vijayanagar**，持续 **10年** (`add_location_modifier = { modifier = preserved_vijayanagar years = 10 mode = add }`)

**选项 B：`flavor_vij.18.b`**
- **目标地区**：
  - 繁荣度获得 **微弱增益** (`change_prosperity = prosperity_weak_bonus`)

**背景介绍**：
维贾亚纳加尔曾是南印度强大的帝国中心，其首都维贾亚纳加尔城以宏伟的“胜利之城”建筑群闻名。当非印度教势力占领该城并面对这座象征前朝荣耀与信仰的建筑时，统治者面临抉择：是彻底抹去其物质与精神象征以巩固统治并获取财富，还是采取相对温和的方式，尝试在占领下维持其部分繁荣。

**完整事件代码**：
```pdx
flavor_vij.18 = {
	hide_portraits = yes
	type = country_event
	title = flavor_vij.18.title
	desc = flavor_vij.18.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	trigger = {
		religion != religion:hindu
		owns = location:vijayanagar
		location:vijayanagar = {
			location_rank = location_rank:city
			has_building = building_type:city_of_victory
		}

	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:clergy }

		location:vijayanagar = {
			save_scope_as = target_location
		}

		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.18.a

		location:vijayanagar = {
			destroy_building = "building(building_type:city_of_victory|owner)"
			change_prosperity = prosperity_ultimate_penalty
			change_development = development_extreme_penalty
		}

		add_gold = {
			value = scope:target_location.development
			multiply = 50
		}

		scope:target_location = {
			add_location_modifier = {
				modifier = preserved_vijayanagar
				years = 10
				mode = add
			}
		}
	}

	option = {
		name = flavor_vij.18.b

		scope:target_location = {
			change_prosperity = prosperity_weak_bonus
		}
	}
}
```