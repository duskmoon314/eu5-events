## flavor_loi.10 诺斯-盖尔文化抉择

**时间范围**：无特定起止日期（`from` 和 `to` 未定义），事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**：
- 国家主流文化为 **诺斯-盖尔文化**（`culture = culture:norse_gael`）。
- 并且满足以下任一条件：
  - 当前统治者所属文化的语言为 **斯堪的纳维亚语系**（`ruler ?= { culture.language = language:scandinavian_language }`）。
  - 或 当前宗主国所属文化的语言为 **斯堪的纳维亚语系**（`overlord ?= { culture.language = language:scandinavian_language }`）。

**关键效果**：

**选项 A：拥抱诺斯根源**
- 将国家主流文化更改为一个特定的 **诺斯文化**（`change_culture = scope:nordic_culture`）。该文化根据触发条件确定：若宗主国为斯堪的纳维亚语系文化，则使用宗主国文化；若统治者为斯堪的纳维亚语系文化，则使用统治者文化；否则默认使用 **挪威文化**。
- 若宫廷语言不是斯堪的纳维亚语系，则将其设置为新文化的方言（`set_court_language = scope:nordic_culture.dialect`）。
- 若国家拥有政府改革 **“凯尔特传统”**（`government_reform:celtic_traditions_reform`），则移除该改革。
- 国家获得 **轻度稳定性惩罚**（`add_stability = stability_mild_penalty`）。
- 所有外交范围内的、文化语言为斯堪的纳维亚语系的国家，将对我国获得 **“采纳我方文化”** 好感度修正（`modifier = opinion_loi_10_adopted_our_culture`）。

**选项 B：抵制同化**
- 国家主流文化获得 **“激进传统”** 文化传统加成（`add_cultural_tradition = cultural_tradition_radical_bonus`）。
- 国家获得 **轻度稳定性奖励**（`add_stability = stability_mild_bonus`）。

**背景介绍**：
此事件模拟了历史上诺斯-盖尔文化地区（如爱尔兰、苏格兰部分岛屿及沿海地区）所面临的文化认同抉择。这些地区在维京时代深受斯堪的纳维亚殖民者和统治者的影响，形成了独特的诺斯-盖尔混合文化。随着时间推移，当地统治者可能需要在强大的斯堪的纳维亚文化影响下，选择是彻底拥抱其诺斯根源，融入更广泛的北欧文化圈，还是抵制同化，强化自身独特的凯尔特与维京混合的文化传统，以维持独立身份。

**完整事件代码**：
```pdx
flavor_loi.10 = {
	type = country_event
	fire_only_once = yes	
	title = flavor_loi.10.title
	desc = flavor_loi.10.desc

	trigger = {
		culture = culture:norse_gael
		OR = {
			ruler ?= { culture.language = language:scandinavian_language }
			overlord ?= { culture.language = language:scandinavian_language }
		}
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		if = {
			limit = { overlord ?= { culture.language = language:scandinavian_language } }
			overlord.culture = { save_scope_as = nordic_culture }
		}
		else_if = {
			limit = { ruler ?= { culture.language = language:scandinavian_language } }
			ruler.culture = { save_scope_as = nordic_culture }
		}
		else = {
			culture:norwegian = { save_scope_as = nordic_culture }
		}
		region:scandinavian_region = { save_scope_as = scandinavia }
	}

	# embrace norse roots
	option = {
		name = flavor_loi.10.a

		change_culture = scope:nordic_culture
		if = {
			limit = { court_language != language:scandinavian_language }
			set_court_language = scope:nordic_culture.dialect
		}
		if = {
			limit = { has_reform = government_reform:celtic_traditions_reform }
			remove_reform = government_reform:celtic_traditions_reform
		}
		add_stability = stability_mild_penalty
		every_country = {
			limit = { 
				culture.language = language:scandinavian_language
				within_diplomatic_range = ROOT
			}
			add_opinion = { target = ROOT modifier = opinion_loi_10_adopted_our_culture }
		}
	}

	# resist
	option = {
		name = flavor_loi.10.b
		culture = { add_cultural_tradition = cultural_tradition_radical_bonus }
		add_stability = stability_mild_bonus
	}
}
```