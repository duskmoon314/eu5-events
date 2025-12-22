## flavor_fra.534 弗勒里统治的终结

### 时间范围
**1725.1.1 - 1800.1.1**
- **触发概率**：每月 10% 概率

### 触发条件
事件仅在满足以下所有条件时触发：
1. 国家拥有统治者。
2. 名为 `andre_hercule_fleury` 的人物存在。
3. 人物 `andre_hercule_fleury` 已死亡。
4. 国家拥有修正 `fra_fleury_ministry`。

### 关键效果
事件提供两个选项：

**选项 A：`<统治者>` 将在没有首席大臣的情况下继续统治！**
- **历史选项**：是
- 移除国家修正 `fra_fleury_ministry`。
- 增加少量合法性惩罚。
- 为统治者（`fra_ruler`）添加一个持续 **25年** 的人物修正 `fra_no_chief_minister`。
- **AI 选择权重**：50%

**选项 B：随着弗勒里的去世，增加对议会的依赖**
- 增加少量稳定性奖励。
- 移除国家修正 `fra_fleury_ministry`。
- 为统治者（`fra_ruler`）添加一个持续 **15年** 的人物修正 `fra_reliance_on_ministers`。
- **AI 选择权重**：50%

### 背景介绍
该事件标志着法国红衣主教安德烈-埃居尔·德·弗勒里漫长而具有影响力的统治时期的结束。作为路易十五的首席大臣，弗勒里在1726年至1743年间实际统治着法国，其政策以财政审慎和维持欧洲和平而著称。他的去世为法国政府带来了一个转折点，引发了关于未来权力结构的问题：是国王亲政，还是更多地依赖大臣会议。

### 完整事件代码
```plaintext
flavor_fra.534 = { # End of Fleury Reign # Fleury will be scripted to 'die', although this paves the way for Machault and Marc-Pierre
	type = country_event
	fire_only_once = yes
 	title = flavor_fra.534.title
 	desc = flavor_fra.534.desc

	dynamic_historical_event = {
		tag = FRA
		from = 1725.1.1
		to = 1800.1.1
		monthly_chance = 10
	}

 	trigger = {
		has_ruler = yes
		exists = character:andre_hercule_fleury
		character:andre_hercule_fleury ?= {
			is_alive = no
		}
		has_country_modifier = fra_fleury_ministry
 	}

	illustration_tags = {
		10 = regular
		10 = interior
	}	

    immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		ruler ?= {
            save_scope_as = fra_ruler
        }
		if = {
			limit = {
				has_variable = enable_fleury_road_legacy_modifier
			}
			add_country_modifier = { modifier = fra_fleury_national_road_project_legacy years = 5 mode = add }
			remove_country_modifier = fra_fleury_national_road_project
		}
	}

 	option = { # The <ruler> will continue to rule without a chief minister!
		name = flavor_fra.534.a
		historical_option = yes
		remove_country_modifier = fra_fleury_ministry
		add_legitimacy = legitimacy_mild_penalty
        scope:fra_ruler = {
            add_character_modifier = {
                modifier = fra_no_chief_minister
                years = 25
                mode = add
            }
        }
		ai_chance = {
			factor = 0.5
		}
 	}

 	option = { # Increase reliance on the council with Fleury passing
		name = flavor_fra.534.b
		add_stability = stability_mild_bonus
		remove_country_modifier = fra_fleury_ministry
        scope:fra_ruler = {
            add_character_modifier = {
                modifier = fra_reliance_on_ministers
                years = 15
                mode = add
            }
        }
		ai_chance = {
			factor = 0.5
		}
 	}
	after = {
		remove_variable = enable_fleury_road_legacy_modifier
	}
}
```