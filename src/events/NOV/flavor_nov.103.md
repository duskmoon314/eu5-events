## [flavor_nov.103] 诺夫哥罗德对彼得霍夫的影响力带来收益

**时间范围**：1380.1.1 - 1437.1.1，每月 6% 概率

**触发条件**：
- 国家拥有统治者。
- 汉萨同盟（`c:HSA`）存在。
- 国家拥有涅瓦（`location:neva`）地区。
- 涅瓦地区拥有地点修正 `nov_control_of_peterhof_kontor`。

**关键效果**：
- **选项：一项针对汉萨同盟的值得冒险的赌博**
  - 获得大量金钱（`change_gold_effect = { scale = 6 }`）。
  - 涅瓦地区获得显著发展度与繁荣度提升（`change_development = development_severe_bonus`，`change_prosperity = prosperity_severe_bonus`）。
  - 国家获得持续15年的修正 `nov_benefits_of_peterhof`。

**背景介绍**：
在14世纪末至15世纪初，诺夫哥罗德共和国控制了位于涅瓦河口的彼得霍夫贸易站。这一关键据点使其能够对途经此地的汉萨同盟贸易施加影响。本事件模拟了诺夫哥罗德利用这一地理优势，通过向汉萨商人施压或谈判，从繁荣的波罗的海贸易中获取可观经济收益与地区发展的历史可能性。

**完整事件代码**：
```plaintext
flavor_nov.103 = { # Influence Over Peterhof Yields Benefits
	hide_portraits = yes
	type = country_event
	title = flavor_nov.103.title
	desc = flavor_nov.103.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = NOV
		from = 1380.1.1
		to = 1437.1.1
		monthly_chance = 6
	}

	trigger = {
		has_ruler = yes
		country_exists = c:HSA
		owns = location:neva
		location:neva = {
			has_location_modifier = nov_control_of_peterhof_kontor
		}
	}

	immediate = {
		ruler ?= {
			save_scope_as = our_ruler
		}
		c:HSA ?= {
			save_scope_as = hansa_country
		}
	}

	option = { # A worthwhile gamble against the Hansa
		name = flavor_nov.103.a
		change_gold_effect = { scale = 6 }
		location:neva = {
			change_development = development_severe_bonus
			change_prosperity = prosperity_severe_bonus
		}
		add_country_modifier = { modifier = nov_benefits_of_peterhof years = 15 mode = add }
	}
}
```