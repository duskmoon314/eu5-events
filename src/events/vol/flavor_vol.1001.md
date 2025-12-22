## [flavor_vol.1001] 波兰-立陶宛情报事件

**时间范围**  
无明确 `from` 与 `to` 日期限制。该事件为一次性事件（`fire_only_once = yes`），无每月触发概率。

**触发条件**  
事件代码中未明确给出 `trigger` 字段。此事件可能由游戏脚本或特定条件直接调用。

**关键效果**  
- **选项 A (flavor_vol.1001.a)**：
    - **对 立陶宛 (LIT)**：获得针对 **沃里尼亚 (VOL)** 的“宣称王位”宣战理由（`casus_belli:cb_claim_throne`），指定宣称者为 `lit_liubartas_gediminds`（如果该人物存在），持续20年。
    - **对 波兰 (POL)**：获得针对 **加利西亚-沃里尼亚 (HAL)** 的“宣称王位”宣战理由（`casus_belli:cb_claim_throne`），持续20年。
    - *注：此选项未标记为“历史选项”。*

**背景介绍**  
该事件涉及14世纪中叶波兰与立陶宛对沃里尼亚及加利西亚-沃里尼亚地区王位继承权的争夺。事件中提及的德米特里·德德科（Dmytro Dedko）、波列斯瓦夫-耶日二世（Bolesław Jerzy II Piast）和柳巴尔塔斯（Liubartas）均为该时期该地区的关键历史人物，他们的命运与波兰王国和立陶宛大公国的扩张野心紧密相连。

**完整事件代码**
```plaintext
flavor_vol.1001 = { #Poland Lithuania Information Event
	type = country_event
	title = flavor_vol.1001.title
	desc = flavor_vol.1001.desc

	fire_only_once = yes

	illustration_tags = {
		10 = angry
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }

		character:vol_dmytro_dedko = {
			save_scope_as = target_heir
		}
		character:vol_boleslaw_jerzy_ii_piast = {
			save_scope_as = target_ruler
		}
		character:lit_liubartas_gediminds ?= {
			save_scope_as = lit_target_claimant
		}
		c:VOL = { save_scope_as = target_country }
		c:HAL = { save_scope_as = target_country_2 }
	}

	option = {
		name = flavor_vol.1001.a

		show_as_tooltip = {
			c:LIT = {
				add_casus_belli = {
					type = casus_belli:cb_claim_throne
					target = c:VOL
					character = scope:lit_target_claimant
					years = 20
				}
			}
			c:POL = {
				add_casus_belli = {
					type = casus_belli:cb_claim_throne
					target = c:HAL
					years = 20
				}
			}
		}
	}
}
```