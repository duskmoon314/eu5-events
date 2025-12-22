## [flavor_dlh.41] 腐败的禁卫军

**时间范围**  
无明确日期限制（无 `from` 和 `to` 字段），事件可随时触发。

**触发条件**  
- 国家统治者或摄政时的继承人满足以下所有条件：
  - 行政能力（adm）低于 25
  - 外交能力（dip）低于 25
  - 军事能力（mil）低于 25
  - 未拥有角色修正 `dlh_corrupt_guard`
- 国家已采用政府改革 `tughlaq_slave_army_reform`（图格拉奴隶军队改革）

**关键效果**  
- **选项 A**（`flavor_dlh.41.a`）：
  - 对触发事件的统治者或继承人添加角色修正 `dlh_corrupt_guard`，持续 10 年
- **选项 B**（`flavor_dlh.41.b`）：
  - 国家黄金减少 3 个单位（`scale = -3`）

**背景介绍**  
在采用图格拉奴隶军队改革的国家中，当一位能力平庸的统治者或继承人掌权时，其麾下的禁卫军可能因缺乏有效监督而逐渐腐化。这一事件反映了军事精英在弱势君主统治下滥用权力、谋取私利的历史现象，迫使统治者选择是容忍其腐败以维持稳定，还是支付巨额资金以整顿军纪。

**完整事件代码**  
```plaintext
flavor_dlh.41 = {
	type = country_event
	title = flavor_dlh.41.title
	desc = flavor_dlh.41.desc

	image = "gfx/interface/icons/trade_goods/illustrations/icon_goods_slaves_goods.dds"

	trigger = {
		ruler_or_heir_if_regent ?= {
			adm < 25
			dip < 25
			mil < 25
			NOT = { has_character_modifier = dlh_corrupt_guard }
		}

		has_reform = government_reform:tughlaq_slave_army_reform
	}

	immediate = {
		ruler_or_heir_if_regent ?= {
			save_scope_as = target_character
		}	
	}

	option = {
		name = flavor_dlh.41.a
		
		scope:target_character = {
			add_character_modifier = {
				mode = add_and_extend
				modifier = dlh_corrupt_guard
				years = 10
			}
		}
	}

	option = {
		name = flavor_dlh.41.b
		
		change_gold_effect = { scale = -3 }
	}
}
```