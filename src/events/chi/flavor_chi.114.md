## flavor_chi.114 废除科举后的举荐

**时间范围**：无特定时间范围（事件由触发条件决定，无 `from` 和 `to` 限制）
**触发概率**：无 `monthly_chance` 字段，事件由满足触发条件时直接触发

### 触发条件
- 国家已实施政策：`废除科举 (abolish_imperial_examination)`
- 内阁中至少拥有 **1 名** 内阁成员

### 关键效果
**选项 A**（AI 选择概率：基础 75%，若国库资金少于 **3 倍月收入** 则概率降至 0%）
- 国库减少 **3 倍月收入** 的金钱
- 一名新创建的市民阶层人物（年龄 25 岁，行政/外交/军事能力随机 30-80）加入我国
- 该人物获得持续 **永久** 的修正：`chi_personal_recommendation`

**选项 B**（AI 选择概率：25%）
- **历史选项**：`historical_option = yes`
- 触发事件的内阁成员（随机选择）获得持续 **3 年** 的修正：`chi_offended_cabinet_member`
- **隐藏效果**：静默处决新创建的人物

### 背景介绍
在废除科举制度后，传统的官僚选拔体系被打破。朝廷不得不依赖官员的个人举荐来填补职位空缺。这一事件模拟了废除科举后，官员通过私人关系推荐人才入仕的场景。接受举荐需要支付一笔可观的“推荐费”，而拒绝推荐则可能得罪举荐人，影响内阁内部的稳定。

### 完整事件代码
```plaintext
flavor_chi.114 = {
	type = country_event
	title = flavor_chi.114.title
	desc = flavor_chi.114.desc

	trigger = {
		has_policy = abolish_imperial_examination
		any_cabinet_character = {
			count >= 1
		}
	}

	illustration_tags = {
		10 = regular
		10 = interior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		random_cabinet_character = {
			save_scope_as = recommending_character
		}
		create_character = {
			estate = estate_type:burghers_estate
			age = 25
			adm = { 30 80 }
			dip = { 30 80 }
			mil = { 30 80 }
			create_in_limbo = yes
			save_scope_as = target_character
		}
	}

	option = {
		name = flavor_chi.114.a

		ai_chance = {
			factor = 0.75
			modifier = {
				factor = 0
				trigger = {
					gold < {
						value = monthly_income_trade_and_tax
						multiply = 3
					}
				}
			}
		}

		change_gold_effect = { scale = -3 }
		scope:target_character = {
			move_country = ROOT
		}
		scope:target_character = {
			add_character_modifier = {
				mode = replace
				modifier = chi_personal_recommendation
				years = -1
			}
		}
	}

	option = {
		name = flavor_chi.114.b

		ai_chance = {
			factor = 0.25
		}

		scope:recommending_character = {
			add_character_modifier = {
				mode = replace
				modifier = chi_offended_cabinet_member
				years = 3
			}
		}
		hidden_effect = {
			kill_character_silently = {
				target = scope:target_character
			}
		}
	}
}
```