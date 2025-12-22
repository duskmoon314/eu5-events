## flavor_eng.45 约克家族的崛起

**时间范围**：1300.1.1 - 1500.1.1（每月 33% 概率）

**触发条件**：
- 国家拥有统治者。
- 国家拥有或拥有非宗主附庸国拥有约克（York）地区。
- 统治者是 `character:eng_edward_iii`（爱德华三世）或其子嗣。
- 统治者的王朝是 `dynasty:plantagenet_dynasty`（金雀花王朝）。
- 在金雀花王朝中，存在至少一位符合以下条件的男性成年成员：
  - 不是继承人。
  - 不是统治者。
  - 父亲是爱德华三世。
- 兰开斯特王朝（`dynasty:lancaster_dynasty`）存在至少一位成员。

**关键效果**：
- **选项 `flavor_eng.45.a`**：
  - 效果：从金雀花王朝中随机选择一位符合条件的男性成年成员（非继承人、非统治者、父亲是爱德华三世）及其所有后代，将其王朝变更为约克王朝（`dynasty:york_dynasty`）。
  - 结果：国家获得巨额威望（`prestige_extreme_bonus`）。

**背景介绍**：
该事件模拟了英格兰金雀花王朝内部的分化与约克家族的独立。在14至15世纪，随着爱德华三世的后代不断繁衍，王室内部因继承权和领地问题产生裂痕。当统治家族控制着约克地区，并且兰开斯特家族也已存在时，金雀花王朝的某支系（符合特定条件的男性成员）可能脱离原家族，建立独立的约克王朝，这为后来的玫瑰战争埋下了伏笔。事件反映了中世纪晚期英格兰贵族家族通过改变王朝归属来宣称权力和领土的历史动态。

**完整事件代码**：
```pdx
flavor_eng.45 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.45.title
	desc = flavor_eng.45.desc
	historical_info = flavor_eng.45.historical_info
	dynamic_historical_event = {
		tag = ENG
        tag = GBR
		from = 1300.1.1
		to = 1500.1.1
		monthly_chance = 33
	}


	trigger = {
		has_ruler = yes
		owns_or_non_sovereign_subject_owns = location:york
		OR = {
			ruler ?= character:eng_edward_iii
			ruler.father ?= character:eng_edward_iii
		}
		ruler.dynasty ?= dynasty:plantagenet_dynasty
		dynasty:plantagenet_dynasty = {
			any_character_in_dynasty = {
				is_heir = no
				is_ruler = no
				is_female = no
				is_adult = yes
				exists = father
				father ?= character:eng_edward_iii
			}
		}

		dynasty:lancaster_dynasty ?= {
			any_character_in_dynasty = {
				count > 0
			}
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		dynasty:plantagenet_dynasty = {
			random_character_in_dynasty = {
				limit = {
					is_heir = no
					is_ruler = no
					is_female = no
					is_adult = yes
					father ?= character:eng_edward_iii
				}
				save_scope_as = target_character
				change_dynasty = dynasty:york_dynasty
				every_descendant = {
					change_dynasty = dynasty:york_dynasty
				}				
			}
			scope:target_character.dynasty = { save_scope_as = target_dynasty }
		}
	}

	option = {
		name = flavor_eng.45.a
		show_as_tooltip = {
			scope:target_character = {
				change_dynasty = dynasty:york_dynasty
				every_descendant = {
					change_dynasty = dynasty:york_dynasty
				}				
			}
		}
		add_prestige = prestige_extreme_bonus
	}

}
```