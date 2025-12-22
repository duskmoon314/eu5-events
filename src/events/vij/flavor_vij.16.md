## flavor_vij.16 维查耶那加尔图书馆的建立

### 时间范围
**1340.1.1 - 1400.1.1**，在此期间，每月有 **2%** 的概率触发此事件。

### 触发条件
- 国家必须拥有 **维查耶那加尔（vijayanagar）** 地区。
- **维查耶那加尔（vijayanagar）** 地区必须拥有 **城市（city）** 级别的地块等级。

### 关键效果
**选项 A（flavor_vij.16.a）**
- 在触发事件时保存的 **维查耶那加尔（target_location）** 地块上，以 **1倍** 的成本建造一座 **维查耶那加尔图书馆（building_type:library_of_vijayanagar）**。

**选项 B（flavor_vij.16.b）**
- 国家获得 **轻微的威望惩罚（prestige_mild_penalty）**。

### 背景介绍
在14世纪，维查耶那加尔帝国正处于其崛起和扩张的早期阶段。作为南印度的重要政权，帝国的统治者们开始注重文化、知识和行政体系的建设。建立一座大型图书馆，不仅是为了收藏和保护珍贵的文献与知识，也是为了彰显帝国的文明程度、巩固统治合法性，并为未来的行政管理和学术发展奠定基础。这一事件反映了帝国从军事征服向文化治理的转变。

### 完整事件代码
```plaintext
flavor_vij.16 = {
	type = country_event
	title = flavor_vij.16.title
	desc = flavor_vij.16.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = VIJ
		from = 1340.1.1
		to = 1400.1.1
		monthly_chance = 2
	}

	trigger = {
		owns = location:vijayanagar
		location:vijayanagar = {
			location_rank = location_rank:city
		}
	}

	immediate = {
		location:vijayanagar = {
			save_scope_as = target_location
		}

		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_vij.16.a

		scope:target_location = {
			construct_building = {
				building_type = building_type:library_of_vijayanagar
				cost_multiplier = 1
			}
		}
	}

	option = {
		name = flavor_vij.16.b

		add_prestige = prestige_mild_penalty
	}
}
```