## flavor_mug.15 昌德拉巴德的城市发展

**时间范围**  
1700.1.1 - 1821.1.1（每月 10% 概率触发）

**触发条件**  
- 玩家控制 `location:chandrabad`（昌德拉巴德地区）

**关键效果**  

**选项 A：flavor_mug.15.a**  
- 将 `target_location`（昌德拉巴德）的等级提升至城市（`location_rank:city`）
- 为该地区提供温和的发展度加成（`development_mild_bonus`）
- 国库损失 2 倍规模的金币（`scale = -2`）

**选项 B：flavor_mug.15.b**  
- 国家声望受到轻微惩罚（`prestige_mild_penalty`）
- 在 `target_location`（昌德拉巴德）中，所有属于玩家的阶层（`pop`）将获得严重的满意度惩罚（`pop_satisfaction_severe_penalty`），并显示自定义提示文本 `mug_location_pops_gain_unrest_tt`

**背景介绍**  
在18世纪至19世纪初，昌德拉巴德作为莫卧儿帝国（MUG）的重要地区，其城市发展与资源管理成为统治者面临的关键抉择。事件反映了当地城市化进程中的两难：投入资金促进建设可能加重财政负担，而忽视发展则可能引发民众不满与社会动荡。这一动态历史事件展现了帝国在边疆地区治理中平衡经济投入与民众稳定的典型挑战。

**完整事件代码**  
```pdx
flavor_mug.15 = {
	type = country_event
	title = flavor_mug.15.title
	desc = flavor_mug.15.desc

	dynamic_historical_event = {
		tag = MUG
		from = 1700.1.1
		to = 1821.1.1
		monthly_chance = 10
	}

	fire_only_once = yes

	immediate = {
		ruler_or_regent ?= {
			save_scope_as = target_character
		}

		location:chandrabad = {
			save_scope_as = target_location
		}
	}

	trigger = {
		location:chandrabad.owner ?= root
	}

	option = {
		name = flavor_mug.15.a

		scope:target_location = {
			change_location_rank_effect = { location_rank = location_rank:city }
			change_development = development_mild_bonus
		}

		change_gold_effect = { scale = -2 }
	}

	option = {
		name = flavor_mug.15.b

		add_prestige = prestige_mild_penalty

		custom_tooltip = {
			text = mug_location_pops_gain_unrest_tt
			scope:target_location = {
				every_pop = {
					limit = {
						owner = root
					}
					add_pop_satisfaction = pop_satisfaction_severe_penalty
				}
			}
		}
	}
}
```