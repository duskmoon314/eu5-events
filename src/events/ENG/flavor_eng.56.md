## [flavor_eng.56] 瓦特·泰勒起义的后果

**时间范围**：无特定 `from` 和 `to` 日期，为满足条件后一次性触发的事件。

**触发条件**：
- 国家必须满足以下任一情况：
  - 存在名为“瓦特·泰勒起义”的叛军。
  - 正处于内战状态。
- 角色 `eng_wat_tyler` 必须存活。
- 伦敦地区必须满足以下任一情况：
  - 地区所有者为本国，但控制者不是本国或地区正被围城。
  - 地区所有者不是本国，且所有者是一个叛军国家。

**关键效果**：
- **选项 A (历史选项)**：
  - 随机处决一名内阁成员。
  - 如果角色 `eng_simon_sudbury` 存在，则将其处决。
  - 国家声望：轻微惩罚。
  - 国家稳定度：轻微惩罚。
  - 政府点数：极端惩罚。
  - 伦敦地区繁荣度：微弱惩罚。
- **选项 B**：
  - 国家声望：微弱惩罚。
  - 国家稳定度：微弱惩罚。
  - 政府点数：严重惩罚。
  - 国库资金：减少相当于6个月贸易与税收收入的总和。

**背景介绍**：
1381年，英格兰爆发了由瓦特·泰勒领导的农民起义，这是中世纪英格兰规模最大的一次民众暴动。起义的直接诱因是人头税的征收，但更深层的原因是黑死病后劳动力短缺引发的社会矛盾、封建压迫以及农民对自由和权利的渴望。起义军一度攻入伦敦，并与年轻的国王理查二世进行谈判。事件反映了中世纪晚期英格兰深刻的社会危机和王权与民众之间的紧张关系。

**完整事件代码**：
```pdx
flavor_eng.56 = {
	type = country_event

	fire_only_once = yes

	title = flavor_eng.56.title
	desc = flavor_eng.56.desc

	trigger = {
		OR = {
			any_rebel = { rebel_name_key = wat_tyler_rebellion }
			in_civil_war = yes
		}
		character:eng_wat_tyler ?= { is_alive = yes }
		location:london = {
			OR = {
				AND = {
					owner = root
					OR = {
						controller != root
						has_siege = yes
					}
				}
				AND = {
					NOT = { owner = root }
					owner = { is_rebel_country = yes }
				}
			}
		}
	}

	illustration_tags = {
        10 = angry
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:peasants_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_eng.56.a
		historical_option = yes

		while = {
			count = 1
			random_cabinet_character = {
				kill_character = {
					target = this
					reason = beheading
				}
			}
		}

		character:eng_simon_sudbury ?= {
			kill_character = {
				target = this
				reason = beheading
			}
		}

	add_prestige = prestige_mild_penalty
	add_stability = stability_mild_penalty
	add_government_power = government_power_extreme_penalty

		location:london = { change_prosperity = prosperity_weak_penalty }
	}

	option = {
		name = flavor_eng.56.b

	add_prestige = prestige_weak_penalty
	add_stability = stability_weak_penalty
	add_government_power = government_power_severe_penalty

	add_gold = {
		value = root.monthly_income_trade_and_tax
		multiply = -6
	}

	}

}
```