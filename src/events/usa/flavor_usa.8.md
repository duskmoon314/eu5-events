## [flavor_usa.8] 美国艺术与科学学院成立

**时间范围**  
事件为一次性触发，无具体起止日期。

**触发条件**  
- 国家处于“殖民地革命”局势中。
- 国家主流文化属于“不列颠文化组”。
- 国家是独立国家（非附庸）。
- 国家首都存在。
- 国家首都位于“东海岸地区”。
- 国家拥有“肖马特”地区。

**关键效果**  
- **选项 A（历史选项）**：在“肖马特”地区建造“美国艺术与科学学院”建筑。
- **选项 B**：社会价值观向“传统主义 vs 创新”的左侧（即“创新”方向）移动。

**背景介绍**  
在北美殖民地革命时期，随着独立意识的觉醒和文化自信的增长，一些知识精英开始倡导建立本土的学术机构，以促进科学、艺术和人文的发展，摆脱对欧洲文化中心的依赖。美国艺术与科学学院的成立设想，正是在这一背景下，由波士顿等地的学者推动，旨在建立一个致力于“促进和传播对艺术和科学有用知识”的全国性学会。

**完整事件代码**
```pdx
flavor_usa.8 = {
	type = country_event
	title = flavor_usa.8.title
	desc = flavor_usa.8.desc

	fire_only_once = yes

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	trigger = {
		is_situation_active = situation:colonial_revolution
		culture = {
			has_culture_group = culture_group:british_group
		}
		is_subject = no
		exists = capital
		capital.region = region:east_coast_region

		owns = location:shawmut
	}

	option = {
		name = flavor_usa.8.a
		historical_option = yes

		location:shawmut = {
			construct_building = {
				building_type = building_type:usa_academy_of_arts_and_sciences
			}
		}
		
	}
	option = {
		name = flavor_usa.8.b
		
		change_societal_value = { type = traditionalist_vs_innovative value = societal_value_move_to_left }
	}
}
```