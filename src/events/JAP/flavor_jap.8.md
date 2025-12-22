## [flavor_jap.8] 武家诸法度（大名）

**时间范围**  
该事件无明确 `from` 和 `to` 日期限制，也未设置 `monthly_chance` 概率，通常由特定条件触发。

**触发条件**  
代码中未明确给出 `trigger` 字段的具体条件。事件通常与日本（JAP）相关，可能涉及大名（daimyo）与幕府的关系状态。

**关键效果**  
- **选项 A**（名称对应本地化键 `flavor_jap.8.a`）：
  - 减少少量威望（`add_prestige = prestige_mild_penalty`）
  - 日本（标签 `c:JAP`）对该国产生轻微不满意见（`add_opinion = { target = c:JAP modifier = opinion_mildly_displeased }`）

**背景介绍**  
“武家诸法度”是江户幕府为统制大名而颁布的一系列法令，旨在规范大名的行为、限制其军事与经济力量，强化幕府权威。该事件可能模拟了大名因违反或抵触这些法令，导致幕府不满并遭受声望损失的情景。

**完整事件代码**
```pdx
flavor_jap.8 = { #Buke Shohatto (daimyo)
	type = country_event
	title = flavor_jap.8.title
	desc = flavor_jap.8.desc
	image = "gfx/interface/illustrations/international_organization_types/japanese_shogunate.dds"

	immediate = {
		ruler = { save_scope_as = target_character }
	}

	option = {
		name = flavor_jap.8.a
		add_prestige = prestige_mild_penalty
		add_opinion = { target = c:JAP modifier = opinion_mildly_displeased }
	}
}
```