## [flavor_tur.86] 熟能生巧

**时间范围**  
无明确时间范围（无 `from` 和 `to` 字段）

**触发概率**  
无明确概率（无 `monthly_chance` 字段）

**触发条件**  
- 国家拥有变量 `dilsiz`
- 国家当前拥有统治者
- 变量 `ruler_at_time_of_tur_62` 存在
- 当前统治者与变量 `ruler_at_time_of_tur_62` 为同一人

**关键效果**  
**选项 A**（无标注为历史选项）：
- 国家统治者获得：
  - 行政能力 +3
  - 外交能力 +4

**背景介绍**  
该事件反映了奥斯曼帝国（或其他相关国家）统治者通过持续实践与训练提升个人能力的过程。事件触发条件与特定变量及统治者身份紧密关联，体现了统治者个人成长与国家治理能力提升之间的联系。

**完整事件代码**  
```plaintext
flavor_tur.86 = { #Practice Makes Perfect
	type = country_event
	title = flavor_tur.86.title
	desc = flavor_tur.86.desc

	historical_info = flavor_tur.86.historical_info


	trigger = {

		has_variable = dilsiz

		has_ruler = yes

		exists = var:ruler_at_time_of_tur_62
		ruler = var:ruler_at_time_of_tur_62

	}

	immediate = {
		root.ruler = { save_scope_as = target_ruler }
	}

	option = {
		name = flavor_tur.86.a

		root.ruler = {
			add_adm = 3
			add_dip = 4
		}
	}

	after = {
		remove_variable = ruler_at_time_of_tur_62
	}
}
```