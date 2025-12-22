## flavor_geo.11 强大的邻国

**时间范围**：1340.1.1 - 1390.6.1，每月 1% 概率触发

**触发条件**：
- 格鲁吉亚（GEO）未处于战争状态。
- 金帐汗国（CHB）国家存在。
- 金帐汗国（CHB）：
  - 不是附庸国。
  - 未处于战争状态。
  - 未处于破产状态。
- 格鲁吉亚（GEO）与金帐汗国（CHB）存在同盟关系。
- 格鲁吉亚（GEO）不是金帐汗国（CHB）的附庸。
- 格鲁吉亚（GEO）相对于金帐汗国（CHB）的实力比值小于 0.5。

**关键效果**：
- **选项 A (flavor_geo.11.a)**：
  - 对金帐汗国（CHB）设置一个隐藏变量 `geo_accepted_tribute`。
  - 使格鲁吉亚（GEO）成为金帐汗国（CHB）的朝贡国（`subject_type:tributary`）。
- **选项 B (flavor_geo.11.b)**：
  - 金帐汗国（CHB）获得对格鲁吉亚（GEO）的宣战理由：附庸国独立（`casus_belli:cb_subject_broke_free`）。

**背景介绍**：
在14世纪中后期，随着蒙古帝国的扩张与分裂，其继承者之一金帐汗国崛起为东欧与高加索地区的强大势力。位于高加索南部的格鲁吉亚王国，虽然曾有过辉煌的时期，但此时国力已相对衰落，并处于金帐汗国的势力影响范围边缘。面对这个强大且邻近的游牧帝国，格鲁吉亚的统治者面临着艰难的战略抉择：是选择臣服以换取和平与生存空间，还是冒着战争风险试图维持独立。

**完整事件代码**：
```plaintext
flavor_geo.11 = { #A Powerful Neighbor
	hide_portraits = yes
	type = country_event
	title = flavor_geo.11.title
	desc = flavor_geo.11.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = GEO
		from = 1340.1.1
		to = 1390.6.1
		monthly_chance = 1
	}

	trigger = {
		at_war = no
		country_exists = c:CHB
		c:CHB = {
			is_subject = no
			at_war = no
			is_during_bankruptcy = no
		}
		NOR = {
			has_mutual_scripted_relation = {
				type = relation_type:alliance
				target = c:CHB
			}
			is_subject_of = c:CHB
		}
		relative_strength = {
			target = c:CHB
			value < 0.5
		}
	}

	illustration_tags = {
		10 = interior
		10 = angry
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		save_scope_as = target_country
		ruler_or_regent = { save_scope_as = target_character }
		c:CHB = {
			save_scope_as = target_country2
			ruler_or_regent = { save_scope_as = target_character2 }
		}
	}

	option = {
		name = flavor_geo.11.a

		c:CHB = {
			hidden_effect = {
				set_variable = geo_accepted_tribute
			}
		}
		make_subject_of = {
			target = c:CHB
			type = subject_type:tributary
		}

	}
	option = {
		name = flavor_geo.11.b

		c:CHB = {
			add_casus_belli = {
				type = casus_belli:cb_subject_broke_free
				target = ROOT
			}
		}
	}

	after = {
		c:CHB = {
			trigger_event_silently = flavor_geo.12
		}
	}
}
```