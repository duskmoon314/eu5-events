## [flavor_chi.82] 事件名（基于标题推测：与女真事务相关的事件）

**时间范围**  
此事件为动态历史事件，无固定的 `from` 和 `to` 日期限制，其触发依赖于游戏进程中的条件。事件未指定 `monthly_chance`，因此触发概率由游戏引擎根据 `trigger` 条件动态计算。

**触发条件**  
- 目标角色（`scope:target_character`）必须存活（`is_alive = yes`）。

**关键效果**  
**选项 A (flavor_chi.82.a):**
- **财政支出**：国库减少相当于6倍规模的金币（`change_gold_effect = { scale = -6 }`）。
- **附庸关系**：对列表中所有属于本国（`ROOT`）附庸的女真势力（`list_of_jurchens`），大幅降低其独立倾向（`add_liberty_desire = liberty_desire_severe_minus`）。
- **统治合法性**：获得适度的合法性加成（`add_legitimacy = legitimacy_mild_bonus`）。

**选项 B (flavor_chi.82.b):**
- **国家威望**：获得适度的威望加成（`add_prestige = prestige_mild_bonus`）。

**背景介绍**  
此事件涉及明朝（或控制相关地区的国家）与东北女真各部的关系。事件可能模拟了中央政权通过经济手段（如赏赐、贸易特许或直接财政支出）来安抚或笼络女真首领，以换取其忠诚度、降低边疆叛乱风险，并巩固自身统治合法性的历史情境。选项代表了在财政成本与政治稳定（或威望）之间的不同策略权衡。

**完整事件代码**
```pdx
flavor_chi.82 = {
	type = country_event
	title = flavor_chi.82.title
	desc = flavor_chi.82.desc
	
	illustration_tags = {
		10 = regular
		10 = exterior
	}

	immediate = {
		event_illustration_poptype_effect = { foreground = pop_type:burghers background = pop_type:soldiers }
		location:nurgan = {
			save_scope_as = target_location
		}
	}

	trigger = {
		scope:target_character = {
			is_alive = yes
		}
	}

	option = {
		name = flavor_chi.82.a

		change_gold_effect = { scale = -6 }

		every_in_list = {
			list = list_of_jurchens
			limit = {
				is_subject_of = ROOT
			}
			add_liberty_desire = liberty_desire_severe_minus
		}

		add_legitimacy = legitimacy_mild_bonus
	}

	option = {
		name = flavor_chi.82.b

		add_prestige = prestige_mild_bonus
	}
}
```