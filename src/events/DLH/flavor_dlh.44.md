## [flavor_dlh.44] 德里古塔修缮

**时间范围**  
无明确起止日期（`from` 和 `to` 未定义），事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**  
- 事件所属国家（`root`）拥有德里地区（`location:delhi`）的所有权。
- 德里地区内存有名为“库特卜塔”（`work_of_art:qutb_minar`）的艺术品。

**关键效果**  
- **选项 A（`flavor_dlh.44.a`）**  
  - 将德里地区内“库特卜塔”艺术品的品质提升 15 点（`change_art_quality = 15`）。  
  - 国家财政减少 2 倍规模的金币（`change_gold_effect = { scale = -2 }`）。  

- **选项 B（`flavor_dlh.44.b`）**  
  - 国家威望受到轻度惩罚（`add_prestige = prestige_mild_penalty`）。  

**背景介绍**  
库特卜塔是德里苏丹国时期建造的一座标志性胜利塔，始建于 12 世纪末，后经多次扩建与修缮，成为印度伊斯兰建筑的重要典范。作为德里地区的历史象征，其维护与修缮不仅关乎文化遗产的保存，也影响着统治者的声望与财政负担。本事件模拟了统治者面对这一历史遗迹维护决策时的权衡——是投入资源提升其艺术价值，还是因忽视维护而承受声望损失。

**完整事件代码**  
```plaintext
flavor_dlh.44 = {
	type = country_event
	title = flavor_dlh.44.title
	desc = flavor_dlh.44.desc

	illustration_tags = {
		10 = exterior
		10 = regular
	}

	fire_only_once = yes

	trigger = {
		location:delhi = {
			owner ?= root
			any_work_of_art_in_location = {
				this = work_of_art:qutb_minar
			}
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:delhi = {
			save_scope_as = target_location
		}

		ruler_or_regent ?= {
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_dlh.44.a
		
		scope:target_location = {
			random_work_of_art_in_location = {
				limit = {
					this = work_of_art:qutb_minar
				}
				change_art_quality = 15
			}
		}

		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_dlh.44.b
		
		add_prestige = prestige_mild_penalty
	}
}
```