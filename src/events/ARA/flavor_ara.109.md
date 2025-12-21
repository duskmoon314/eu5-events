## [flavor_ara.109] 拉莫雷内塔（La Moreneta）

### 时间范围
- **起始日期**：1402.1.1
- **结束日期**：无明确结束日期（`current_year >= 1402`）
- **触发概率**：一次性事件（`fire_only_once = yes`），无每月概率

### 触发条件
- 当前年份 ≥ 1402年
- 国家拥有变量 `montserrat_free`
- 国家拥有巴塞罗那地区（`location:barcelona`）

### 关键效果
**选项 A**（`flavor_ara.109.a`）：
- 减少国家 50% 的金钱（`change_gold_effect = { scale = -0.50 }`）
- 增加宗教影响力（`add_religious_influence = religious_influence_mild_bonus`）

**选项 B**（`flavor_ara.109.b`）：
- 自定义提示文本（`custom_tooltip = flavor_ara.109.b.tt`）
- 隐藏效果：国家所有神职人员阶层人口满意度大幅下降（`add_pop_satisfaction = pop_satisfaction_severe_penalty`）

### 背景介绍
“拉莫雷内塔”是加泰罗尼亚地区蒙特塞拉特修道院中著名的黑色圣母像的昵称，自中世纪以来一直是加泰罗尼亚重要的宗教与文化象征。该事件模拟了阿拉贡王国（或控制巴塞罗那地区的国家）在1402年后，围绕这一圣像可能发生的宗教决策，反映了中世纪晚期统治者如何在宗教奉献、财政支出与阶层关系之间进行权衡。

### 完整事件代码
```pdx
flavor_ara.109 = { #La Moreneta
	type = country_event
	title = flavor_ara.109.title
	desc = flavor_ara.109.desc
	fire_only_once = yes

	trigger = {
		current_year >= 1402
		has_variable = montserrat_free
		owns = location:barcelona
	}
	
	illustration_tags = {
		10 = happy
		10 = interior
	}
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_ara.109.a
		change_gold_effect = { scale = -0.50 }
		add_religious_influence = religious_influence_mild_bonus
	}

	option = {
		name = flavor_ara.109.b
		custom_tooltip = flavor_ara.109.b.tt
		hidden_effect = {
			ROOT = {
				every_pop = {
					limit = {
						owner = root
						pop_type = pop_type:clergy
					}
					add_pop_satisfaction = pop_satisfaction_severe_penalty
				}
			}
		}
	}
}
```