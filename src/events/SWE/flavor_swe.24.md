## flavor_swe.24 瑞典王位继承危机

### 时间范围
- **事件窗口**：1800.1.1 - 1810.1.1
- **触发概率**：每月 5% 概率

### 触发条件
- 国家标签为 **SWE**（瑞典）。
- 当前统治者（ruler）的行政（adm）、外交（dip）和军事（mil）能力均 **低于 50**。
- 瑞典 **不拥有** 日内瓦（Geneve）地区。

### 关键效果
**选项 A：flavor_swe.24.a**
- **历史选项**：是
- 将当前统治者标记为“被剥夺继承权”（添加 `disinherited` 人物修正，持续时间为永久）。
- 在所有其统治的国家中，**移除该统治者**。
- 将该统治者 **迁移至日内瓦地区的所有者国家**。

**选项 B：flavor_swe.24.b**
- 国家获得 **大幅稳定度加成**（`stability_severe_bonus`）。

### 背景介绍
此事件模拟了19世纪初瑞典可能面临的一场王位继承危机。当一位能力全面不足的统治者执政，且瑞典尚未控制具有战略或象征意义的日内瓦地区时，国内可能爆发对其统治合法性的严重质疑。事件提供了两种应对路径：一是遵循历史逻辑，废黜无能的君主并将其流放；二是付出巨大代价维持稳定，试图巩固统治。

### 完整事件代码
```plaintext
flavor_swe.24 = {
	hide_portraits = yes
	type = country_event
	title = flavor_swe.24.title
	desc = flavor_swe.24.desc
	historical_info = flavor_swe.24.historical_info

	fire_only_once = yes
	dynamic_historical_event = {
		tag = SWE
		from = 1800.1.1
		to = 1810.1.1
		monthly_chance = 5
	}

	trigger = {
		ruler ?= {
			adm < 50
			dip < 50
			mil < 50
		}
		NOT = { owns = location:geneve }
	}

	illustration_tags = {
        10 = regular
        10 = exterior
    }

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		ruler = {
			save_scope_as = former_ruler
		}
	}

	option = {
		name = flavor_swe.24.a
		historical_option = yes
		scope:former_ruler = {
			hidden_effect = { add_character_modifier = { modifier = disinherited years = -1 mode = add_and_extend } }

			every_ruling_countries = {
				scope:former_ruler = { remove_ruler = prev }
			}

			move_country = location:geneve.owner
		}
	}
	option = {
		name = flavor_swe.24.b
		add_stability = stability_severe_bonus
	}
}
```