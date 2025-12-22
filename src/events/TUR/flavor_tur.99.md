## [flavor_tur.99] 野心的代价（帕尔加勒·易卜拉欣帕夏）

### 时间范围
- **事件窗口**：1537年1月1日 - 1637年1月1日
- **触发概率**：每月 5% 概率

### 触发条件
事件仅在满足以下所有条件时可能触发：
- 国家拥有君主。
- 君主满足以下条件：
  - 拥有王朝。
  - 已婚。
  - 至少有一位配偶在世。
- 政府权力低于 80。
- 内阁中存在至少一位符合以下任一条件的角色：
  - 没有王朝。
  - 拥有王朝，但其王朝与君主的王朝不同。
- 满足以下任一条件：
  - 拥有变量 `ottoman_imperial_harem`。
  - 拥有政策 `harem_policy`。
  - 拥有政策 `valide_sultan_court_policy`。

### 关键效果
事件提供两个选项：

1.  **选项 A** (`flavor_tur.99.a`)
    - **历史选项**：是
    - **效果**：
      - 处决被标记为 `minister` 的内阁角色。
      - 增加政府权力（`government_power_mild_bonus`）。

2.  **选项 B** (`flavor_tur.99.b`)
    - **效果**：
      - 显示自定义提示 `ottoman_execution_refusal.tt`。
      - 改变社会价值观：使神秘主义与法学倾向向“神秘主义”方向移动（`societal_value_move_to_left`）。
      - 减少政府权力（`government_power_weak_penalty`）。

### 背景介绍
此事件影射了奥斯曼帝国历史上著名的帕尔加勒·易卜拉欣帕夏的兴衰。他出身奴隶，凭借才华与苏莱曼大帝的宠信，一路晋升至大维齐尔（宰相），权倾朝野。然而，他的巨大权力、财富以及与苏丹的亲密关系（包括迎娶苏丹的妹妹）最终引发了宫廷内外的嫉妒与猜忌。事件模拟了君主面临一位权势过重、可能威胁王权或引发宫廷内斗的非王室核心成员时，所面临的抉择：是果断清除潜在威胁以巩固权力，还是选择容忍但承受政治代价并可能助长宗教保守势力。

### 完整事件代码
```pdx
flavor_tur.99 = { #The Price of Ambition (Pargalı Ibrahim Pasha)
	type = country_event
	title = flavor_tur.99.title
	desc = flavor_tur.99.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1537.1.1
		to = 1637.1.1
		monthly_chance = 5
	}

	historical_info = flavor_tur.99.historical_info

	trigger = {

		has_ruler = yes
		ruler ?= {
			has_dynasty = yes
			is_married = yes
			any_spouse = {
				is_alive = yes
			}
		}

		government_power < 80

		any_cabinet_character ?= {
			OR = {
				has_dynasty = no
				AND = {
					has_dynasty = yes
					dynasty != root.ruler.dynasty
				}

			}
		}

		OR = {
			has_variable = ottoman_imperial_harem
			has_policy = harem_policy
			has_policy = valide_sultan_court_policy
		}
	}

	immediate =  {

		root.ruler = { save_scope_as = target_ruler }

		ruler = {
			random_spouse = {
				limit = {
					is_alive = yes
				}
				save_scope_as = ambitious_wife
			}
		}

		random_cabinet_character = {
			limit = {
				OR = {
					has_dynasty = no
					AND = {
						has_dynasty = yes
						dynasty != root.ruler.dynasty
					}

				}
			}
			save_scope_as = minister
		}
	}

	option = {
		name = flavor_tur.99.a
		historical_option = yes

		kill_character = {
			target = scope:minister
			reason = execution
			killer = ruler
		}

		add_government_power = government_power_mild_bonus
	}

	option = {
		name = flavor_tur.99.b

		custom_tooltip = ottoman_execution_refusal.tt

		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_left }

		add_government_power = government_power_weak_penalty
	}
}
```