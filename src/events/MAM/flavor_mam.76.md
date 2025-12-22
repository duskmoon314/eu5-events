## [flavor_mam.76] 马穆鲁克朝觐官事件

**时间范围**  
无明确起止日期（无 `from` 和 `to` 字段），事件在满足触发条件后可能发生。

**触发概率**  
无明确 `monthly_chance` 字段，事件触发依赖条件满足。

**触发条件**  
- 国家宗教属于穆斯林宗教组（`religion.group = religion_group:muslim`）。
- 国家拥有变量 `mamluk_amir_al_hajj`。
- 该变量对应的人物必须存活（`is_alive = yes`）且其所有者（`owner`）为当前国家（`root`）。

**关键效果**  
- **选项 A**（`flavor_mam.76.a`）：
  - 减少少量威望（`add_prestige = prestige_mild_penalty`）。
  - 社会价值观向“神秘主义”方向轻微偏移（`change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }`）。

**背景介绍**  
该事件涉及马穆鲁克苏丹国（或类似穆斯林政权）中一位负责管理朝觐事务的官员（“朝觐官”）。朝觐是伊斯兰教的核心功课之一，其组织与安全对统治者的威望和宗教合法性至关重要。事件可能反映了朝觐过程中出现的争议、管理失误或宗教压力，迫使统治者在威望与宗教倾向之间做出权衡。

**完整事件代码**
```pdx
flavor_mam.76 = { #GRAVEYARD
	hide_portraits = yes
	type = country_event
	title = flavor_mam.76.title
	desc = flavor_mam.76.desc
	trigger = {
		religion.group = religion_group:muslim
		has_variable = mamluk_amir_al_hajj
		var:mamluk_amir_al_hajj ?= {
			is_alive = yes
			owner = root
		}
	}
		
	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}
		var:mamluk_amir_al_hajj = {
			save_scope_as = target_character2
		}
		event_illustration_government_estate_effect = yes
	}

	option = {
		name = flavor_mam.76.a
		add_prestige = prestige_mild_penalty
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_tiny_move_to_left }
	}
}
```