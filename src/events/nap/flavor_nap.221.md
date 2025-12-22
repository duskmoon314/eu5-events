## flavor_nap.221 丈夫的王冠——无实权的国王

**时间范围**  
无明确 `from` 和 `to` 日期，事件触发后仅发生一次（`fire_only_once = yes`）。

**触发条件**  
- 事件为特定国家事件，触发条件未在代码中明确列出（通常由游戏引擎在特定情境下自动触发）。

**关键效果**  
- **选项 A（历史选项）**  
  - 那不勒斯（NAP）对事件触发国产生负面看法（`opinion_jubilee_bad`）。  
  - 20 天后静默触发事件 `flavor_nap.223`。  
  - 匈牙利（HUN）对事件触发国产生负面看法（`opinion_backward_monarch`）。

- **选项 B**  
  - 事件触发国获得相当于那不勒斯（NAP）两倍月收入（贸易与税收）的金钱。  
  - 那不勒斯（NAP）对事件触发国产生正面看法（`opinion_supportive_monarch`）。  
  - 20 天后静默触发事件 `flavor_nap.222`。  
  - 匈牙利（HUN）对事件触发国产生正面看法（`opinion_supportive_monarch`）。

**背景介绍**  
该事件围绕那不勒斯王国的王权问题展开，聚焦于一位名义上拥有王冠但缺乏实际统治权力的国王。事件可能涉及国王与其配偶之间的关系，以及国内外势力对其统治合法性的看法。选项反映了国王在巩固权力时面临的不同策略：要么接受现状并承受国内外批评，要么采取行动争取支持并获得财政援助。

**完整事件代码**  
```pdx
flavor_nap.221 = { #The Husband's Crown - A Powerless King
	type = country_event

	title = flavor_nap.221.title
	desc = flavor_nap.221.desc

	image = "gfx/interface/illustrations/international_organization_types/catholic_church.dds"
	fire_only_once = yes

	immediate = {
		c:NAP.ruler = {
			save_scope_as = nap_ruler
			first_spouse = {
				save_scope_as = nap_consort
			}
		}
	}
	option = {
		name = flavor_nap.221.a
		historical_option = yes
		c:NAP = {
			add_opinion = { target = root modifier = opinion_jubilee_bad }
			trigger_event_silently = { id = flavor_nap.223  days = 20 }
		}
		c:HUN = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
	}
	option = {
		name = flavor_nap.221.b

		add_gold = {
			value = c:NAP.monthly_income_trade_and_tax
			multiply = 2
		}
		c:NAP = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
			trigger_event_silently = { id = flavor_nap.222  days = 20 }
		}
		c:HUN = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}
	}
}
```