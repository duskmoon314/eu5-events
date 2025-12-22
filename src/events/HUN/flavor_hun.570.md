## 570 亚当·弗兰蒂谢克·科拉尔登场

**时间范围**：1760.1.1 - 1780.1.1 （每月 10% 概率）

**触发条件**：
- 玩家国家（匈牙利）控制 `slovakia_area` 地区内的至少一个省份。
- 该省份的 `local_cultural_unity`（本地文化统一度）小于 1。
- 该省份存在至少一个文化为 `culture:slovak`（斯洛伐克文化）的人口。
- 神圣罗马帝国（`international_organization:hre`）存在。
- 神圣罗马帝国皇帝（`international_organization:hre.leader_country`）存在。

**关键效果**：
- **选项 A** (`flavor_hun.570.a`)：
  - 获得 `government_power_mild_bonus`（少量政府力量加成）。
  - 将新创建的人物 `亚当·弗兰蒂谢克·科拉尔` 移动至玩家国家（匈牙利）。
- **选项 B** (`flavor_hun.570.b`)：
  - 获得对神圣罗马帝国皇帝的 `opinion_good_relations`（良好关系）好感度修正。
  - 将新创建的人物 `亚当·弗兰蒂谢克·科拉尔` 移动至神圣罗马帝国皇帝的国家。

**背景介绍**：
亚当·弗兰蒂谢克·科拉尔（Adam František Kollár，1718-1783）是一位斯洛伐克学者、历史学家和图书馆员，以其在哈布斯堡君主国宫廷中的服务以及对斯拉夫民族权利和文化的辩护而闻名。他曾在维也纳担任宫廷图书馆馆长，并参与了玛丽亚·特蕾莎女皇的教育改革。此事件模拟了这位重要的启蒙运动人物在18世纪中后期登上历史舞台，玩家可以选择将他留在匈牙利为国效力，或将他送往神圣罗马帝国皇帝处，以换取外交上的好处。

**完整事件代码**：
```pdx
flavor_hun.570 = { #Adam František Kollár
	hide_portraits = yes
	type = country_event
	title = flavor_hun.570.title
	desc = flavor_hun.570.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = HUN
		from = 1760.1.1
		to = 1780.1.1
		monthly_chance = 10
	}

	image = "gfx/interface/illustrations/institutions/scientific_revolution.dds"

	immediate = {
		create_character = {
			first_name = name_adam.name_francis
			last_name = kollar_last_name
			birth_date = 1718
			birth_location = location:oravsky_podzamok
			adm = 65
			dip = 85
			mil = 10
			culture = culture:slovak
			save_scope_as = target_character
			create_in_limbo = yes
		}
		international_organization:hre.leader_country = {
			save_scope_as = target_emperor
		}
	}

	trigger = {
		area:slovakia_area = {
			any_location_in_area = {
				owner = root
				local_cultural_unity < 1
				any_pop = {
					culture = culture:slovak
				}
			}
		}
		exists = international_organization:hre
		exists = international_organization:hre.leader_country
	}

	option = {
		name = flavor_hun.570.a
		add_government_power = government_power_mild_bonus
		scope:target_character = {
			move_country = root
		}
	}

	option = {
		name = flavor_hun.570.b
		add_opinion = {
			target = scope:target_emperor
			modifier = opinion_good_relations
		}
		scope:target_character = {
			move_country = scope:target_emperor
		}
	}
}
```