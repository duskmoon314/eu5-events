## [flavor_bra_dynasty.9] 假瓦尔德马之死

**时间范围**  
事件为一次性触发，无明确时间范围（`from` 和 `to` 未定义），触发后不再重复发生。

**触发条件**  
- 国家拥有变量 `bra_fake_waldemar_on_throne`
- 角色 `false_waldemar` 存在
- 角色 `false_waldemar` 已死亡

**关键效果**  
- **选项 A**（名称对应本地化键 `flavor_bra_dynasty.9.a`）：
  - 国家声望受到严重惩罚（`prestige_severe_penalty`）
  - 对角色 `false_waldemar` 及其所有同王朝后代执行以下操作：
    - 将所有后代设为平民出身（`set_lowborn = yes`）
    - 将角色 `false_waldemar` 自身设为平民出身（`set_lowborn = yes`）

**背景介绍**  
该事件处理了自称“瓦尔德马”的冒名者在勃兰登堡统治的终结。当这位假瓦尔德马去世后，国家面临其遗留的政治影响。事件反映了中世纪欧洲频繁出现的王位觊觎者现象，以及统治者死后其家族声誉与地位可能面临的彻底清算。

**完整事件代码**  
```pdx
flavor_bra_dynasty.9 = { #GRAVEYARD
	type = country_event
	title = flavor_bra_dynasty.9.title
	illustration_tags = {
		10 = exterior
		10 = angry
	}
	desc = flavor_bra_dynasty.9.desc
	fire_only_once = yes
	trigger = {
		has_variable = bra_fake_waldemar_on_throne
		exists = character:false_waldemar
		character:false_waldemar = {
			is_alive = no
		}
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		remove_variable = bra_fake_waldemar_on_throne
		character:false_waldemar = {
			save_scope_as = target_character
		}
	}
	option = {
		name = flavor_bra_dynasty.9.a
		add_prestige = prestige_severe_penalty
		scope:target_character = {
			every_descendant =  {
				limit = { dynasty = prev.dynasty }
				set_lowborn = yes
			}
			set_lowborn = yes
		}
	}
}
```