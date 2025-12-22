## [flavor_dlh.59] 德里苏丹国远征

**时间范围**：1340.1.1-1350.1.1（每月 10% 概率）

**触发条件**：
- 国家为德里苏丹国（`DLH`）。
- 国家正处于“德里衰落”（`situation:fall_of_delhi`）局势中。
- 当前统治者是穆罕默德·本·图格鲁克（`character:dlh_muhammad_bin_tughluq`）。

**关键效果**：
- **选项 A**：
  - 如果国家 `KMN` 存在，则对其获得“吞并”（`casus_belli:cb_annex`）的宣战理由。
  - 如果国家 `GWL` 存在，则对其获得“吞并”（`casus_belli:cb_annex`）的宣战理由。
  - 设置变量 `dlh_qarachil_expedition_second`。
  - 设置一个持续10年的计时器变量 `dlh_qarachil_expedition_second_timer`。
  - 显示提示文本 `dlh_benefits_of_subjugating`。
  - 显示成功提示 `success_of_qarachil = yes`。
  - **AI选择概率：10%**

- **选项 B**：
  - 将社会价值观“好战 vs 和解”（`belligerent_vs_conciliatory`）向右移动（即变得更倾向于好战）。
  - **AI选择概率：90%**

**背景介绍**：
此事件模拟了德里苏丹国穆罕默德·本·图格鲁克统治时期，在王朝面临衰落局势下，可能对尼泊尔地区（`nepal_area`）发起的军事远征。图格鲁克以雄心勃勃但往往代价高昂的军事行动闻名，该事件反映了他在内忧外患中试图通过对外征服来巩固权威和转移矛盾的历史可能性。玩家或AI需要在主动扩张（选项A）与调整国内政策倾向（选项B）之间做出选择。

**完整事件代码**：
```pdx
flavor_dlh.59 = {
	type = country_event
	title = flavor_dlh.59.title
	desc = flavor_dlh.59.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = DLH
		from = 1340.1.1
		to = 1350.1.1
		monthly_chance = 10
	}

	trigger = {
		is_situation_active = situation:fall_of_delhi
		ruler ?= character:dlh_muhammad_bin_tughluq
	}

	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:soldiers background = pop_type:soldiers }
		area:nepal_area = {
			save_scope_as = target_area
		}
		ruler = {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_dlh.59.a

		ai_chance = {
			factor = 0.1
		}

		c:KMN ?= {
			ROOT = {
				add_casus_belli = {
					target = PREV
					type = casus_belli:cb_annex
				}
			}
		}
		
		c:GWL ?= {
			ROOT = {
				add_casus_belli = {
					target = PREV
					type = casus_belli:cb_annex
				}
			}
		}
		
		custom_tooltip = {
			set_variable = dlh_qarachil_expedition_second
			set_variable = {
				name = dlh_qarachil_expedition_second_timer
				years = 10
			}
			text = dlh_benefits_of_subjugating
		}
		show_as_tooltip = {
			success_of_qarachil = yes
		}
	}

	option = {
		name = flavor_dlh.59.b

		ai_chance = {
			factor = 0.9
		}
	
		change_societal_value = {
			type = belligerent_vs_conciliatory
			value = societal_value_move_to_right
		}
	}
}
```