## flavor_mos.5 圣谢尔盖·拉多涅日斯基登场

### 时间范围
**1337.1.1 - 1387.1.1**，每月 **5%** 概率触发。

### 触发条件
- 国家的主流宗教为 **东正教**。
- 国家拥有并控制 **罗斯托夫** 地区。
- 国家拥有并控制 **普希金诺** 地区。

### 关键效果
**选项 A (历史选项)**
- 将人物 **谢尔盖·拉多涅日斯基** 移动至本国。
- 在 **普希金诺** 地区，如果尚未存在，则建造一座 **东正教修道院**。
- 获得 **轻微稳定性提升**。
- 社会价值观 **灵性主义 vs 人文主义** 向 **灵性主义** 方向移动。
- 显示自定义提示 `flavor_mos.5.tt1`。

**选项 B**
- 获得 **轻微宗教影响力提升**。
- 社会价值观 **灵性主义 vs 人文主义** 向 **人文主义** 方向移动。
- **隐藏效果**：杀死人物 **谢尔盖·拉多涅日斯基**。

### 背景介绍
该事件模拟了14世纪俄罗斯东正教重要圣徒、谢尔盖·拉多涅日斯基的登场。他出生于罗斯托夫，后成为俄罗斯东正教修道制度的奠基人之一，在普希金诺（即历史上的谢尔盖圣三一修道院所在地）建立了重要的宗教中心。他的出现对莫斯科公国（MOS）及俄罗斯（RUS）的宗教、文化发展产生了深远影响，标志着东正教在罗斯土地上的巩固与修道院文化的兴起。

### 完整事件代码
```plaintext
flavor_mos.5 = {
	type = country_event
	fire_only_once = yes
	title = flavor_mos.5.title
	desc = flavor_mos.5.desc

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1337.1.1
		to = 1387.1.1
		monthly_chance = 5
	}

	trigger = {

		dominant_religion = religion:orthodox

		location:rostov = {
			owner = root
			controller = root
		}

		location:pushkino = {
			owner = root
			controller = root
		}
	}

	immediate = {
		location:pushkino = {
			save_scope_as = target_location
		}

		create_character = {
			first_name = name_sergius
			last_name = of_Radonezh
			adm = 35
			dip = 56
			mil = 12
			female = no
			estate = estate_type:clergy_estate
			artist_skill = 1
			artist = philosopher
			birth_date = 1319.1.1
			birth_location = location:rostov
			save_scope_as = sergius_of_radonezh
			script = mos_sergius_of_radonezh
			create_in_limbo = yes
		}
	}

	option = {
		name = flavor_mos.5.a
		historical_option = yes

		scope:sergius_of_radonezh = { move_country = root }
		location:pushkino = {
			if = {
				limit = {
					NOT = {
						has_building = building_type:orthodox_monastery
					}
				}
				construct_building = {
					building_type = building_type:orthodox_monastery
				}
			}
		}

		add_stability = stability_mild_bonus

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_left
		}

		custom_tooltip = flavor_mos.5.tt1

		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.5.b

		add_religious_influence = religious_influence_mild_bonus

		change_societal_value = {
			type = spiritualist_vs_humanist
			value = societal_value_move_to_right
		}

		hidden_effect = { kill_character_silently = scope:sergius_of_radonezh }

		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.5.historical_info

}
```