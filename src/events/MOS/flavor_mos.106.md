## [flavor_mos.106] 普列奥布拉任斯基与谢苗诺夫斯基近卫团

### 时间范围
**1672年1月1日 - 1752年1月1日**，每月有 **1%** 的概率触发。

### 触发条件
- 国家拥有变量 `preobrazhensky_semenovsky`。
- 政府类型为君主制 (`government_type:monarchy`)。
- 当前统治者 (`ruler`) 满足以下任一条件：
  - 军事能力 (`mil`) 大于 50。
  - 拥有特质 `great`。

### 关键效果
**选项 A (历史选项)**
- 名称：`flavor_mos.106.a`
- 获得少量政府点数 (`government_power_mild_bonus`)。
- 设置变量 `unlocked_advance_preobrazhensky_semyonovsky_imperial_guard` 为 1。
- 显示自定义提示 `enable_preobrazhensky_semyonovsky_imperial_guard_advance`。
- AI 选择权重：100%。

**选项 B**
- 名称：`flavor_mos.106.b`
- 社会价值观 `quality_vs_quantity` 向左移动 (`societal_value_move_to_left`)。
- AI 选择权重：50%。

### 背景介绍
该事件模拟了俄罗斯帝国历史上普列奥布拉任斯基团与谢苗诺夫斯基团这两支精锐近卫部队的建立与发展。它们最初由彼得大帝在17世纪末期创建，作为其军事改革的核心部分，旨在打造一支现代化的、忠诚于君主的常备军。这两个团不仅是军事单位，也成为了新式贵族军官的培养摇篮，对俄罗斯帝国后续的军事体系、政治格局乃至社会结构都产生了深远影响。

### 完整事件代码
```plaintext
flavor_mos.106 = {
	hide_portraits = yes
	type = country_event

	title = flavor_mos.106.title
	desc = flavor_mos.106.desc

	fire_only_once = yes

	dynamic_historical_event = {
		tag = MOS
		tag = RUS
		from = 1672.1.1
		to = 1752.1.1
		monthly_chance = 1
	}

	trigger = {
		has_variable = preobrazhensky_semenovsky
		government_type = government_type:monarchy
		ruler ?= {
			OR = {
				mil > 50
				has_character_modifier = great
			}
		}
	}
	
	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		capital = { save_scope_as = target_location }
		ruler = {
			save_scope_as = target_ruler
		}
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:nobles }	
	}

	option = {
		name = flavor_mos.106.a
		historical_option = yes
		add_government_power = government_power_mild_bonus
		set_variable = { name = unlocked_advance_preobrazhensky_semyonovsky_imperial_guard value = 1 }
		custom_tooltip = enable_preobrazhensky_semyonovsky_imperial_guard_advance
		ai_chance = {
			factor = 1
		}
	}

	option = {
		name = flavor_mos.106.b
		change_societal_value = {
			type = quality_vs_quantity
			value = societal_value_move_to_left
		}
		ai_chance = {
			factor = 0.5
		}
	}

	historical_info = flavor_mos.106.historical_info
}
```