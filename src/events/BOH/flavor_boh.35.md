## flavor_boh.35 勃兰登堡的回应

### 时间范围
- **起始日期**：无明确限制（`from` 字段未定义）
- **结束日期**：无明确限制（`to` 字段未定义）
- **触发概率**：无明确限制（`monthly_chance` 字段未定义）

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **隐藏肖像**：是（`hide_portraits = yes`）
- **事件目标**：无特定触发条件（`trigger` 字段未定义，事件可能由其他机制或条件触发）

### 关键效果
**选项 A**（`flavor_boh.35.a`）：
- **触发前提**：国家拥有继承人（`trigger = { has_heir = yes }`）
- **经济影响**：
  - 支付相当于 **勃兰登堡（BRA）月贸易与税收收入 20 倍** 的金额（`add_gold = { value = c:BRA.monthly_income_trade_and_tax multiply = -20 }`）
- **政治影响**：
  - 将当前继承人设为勃兰登堡的新统治者（`c:BRA = { set_new_ruler = scope:target_character }`）
  - 若该继承人所属王朝中有其他统治者，则 **该统治者所属国家获得相当于勃兰登堡月收入 20 倍** 的金额（`ruler.dynasty = { random_character_in_dynasty = { ... add_gold = { value = c:BRA.monthly_income_trade_and_tax multiply = 20 } } }`）

**选项 B**（`flavor_boh.35.b`）：
- **声望惩罚**：遭受极端声望损失（`add_prestige = prestige_extreme_penalty`）
- **外交影响**：勃兰登堡对该国产生负面看法（`reverse_add_opinion = { target = c:BRA modifier = boh_refused_purchase }`）

### 背景介绍
该事件涉及与勃兰登堡的外交互动，可能反映了围绕王位继承或政治交易的历史情境。选项 A 代表接受勃兰登堡的条件，通过支付巨额资金换取其支持或承认特定继承人；选项 B 则代表拒绝，导致声望受损和双边关系恶化。事件体现了中世纪至近代欧洲常见的王朝政治、继承权交易与外交博弈。

### 完整事件代码
```plaintext
flavor_boh.35 = { #The [GetCountry('BRA').GetLongNameWithNoTooltip] Answer
	hide_portraits = yes
	type = country_event
	title = flavor_boh.35.title

	desc = {
		first_valid = {
			triggered_desc = {
				trigger = { has_heir = no }
				desc = flavor_boh.35.desc_no_heir
			}
			triggered_desc = {
				desc = flavor_boh.35.desc
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:nobles_estate }
		heir ?= { save_scope_as = target_character }
	}

	option = {
		trigger = { has_heir = yes }
		name = flavor_boh.35.a
		add_gold = {
			value = c:BRA.monthly_income_trade_and_tax
			multiply = -20
		}
		c:BRA = {
			set_new_ruler = scope:target_character
			ruler.dynasty = {
				random_character_in_dynasty = {
					limit = { is_ruler = yes }
					owner = {
						add_gold = {
							value = c:BRA.monthly_income_trade_and_tax
							multiply = 20
						}
					}
				}
			}
		}
	}

	option = {
		name = flavor_boh.35.b
		add_prestige = prestige_extreme_penalty
		reverse_add_opinion = { target = c:BRA modifier = boh_refused_purchase }
	}
}
```