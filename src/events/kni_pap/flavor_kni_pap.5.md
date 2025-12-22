## [flavor_kni_pap.5] 教皇与骑士团协议

**时间范围**  
无明确 `from` 和 `to` 日期，事件为条件触发型，无固定时间范围。

**触发条件**  
事件代码中未直接提供 `trigger` 字段，具体触发条件需参考游戏内其他相关脚本或前置事件。

**关键效果**  
事件提供两个选项：

- **选项 A (flavor_kni_pap.5.a)**
  - **历史选项**：是
  - 效果：
    1.  对 `scope:the_from` 对象设置变量 `kni_accept`。
    2.  对 `scope:the_from` 对象拥有的、位于 `west_anatolia_area`（西安纳托利亚地区）的所有省份，将其所有者变更为 `ROOT`（即触发此事件的国家）。

- **选项 B (flavor_kni_pap.5.b)**
  - 效果：
    1.  触发国获得 `prestige_mild_penalty`（轻度威望惩罚）。
    2.  对 `scope:the_from` 对象设置变量 `kni_deny`。

**事件后续**  
无论选择哪个选项，在事件结束后，都会强制非静默触发 `flavor_kni_pap.6` 事件给 `scope:the_from` 对象。

**背景介绍**  
此事件模拟了中世纪晚期或文艺复兴时期，以医院骑士团（可能由 `ROOT` 代表）为一方，与以教皇或某个天主教大国（可能由 `scope:the_from` 代表）为另一方之间，就领土（特指西安纳托利亚地区）归属问题达成的关键协议或进行的交涉。选项A代表接受协议，骑士团获得该地区；选项B代表拒绝协议，骑士团将承受威望损失，并可能影响后续关系。

**完整事件代码**
```pdx
flavor_kni_pap.5 = { 
	type = country_event
	title = flavor_kni_pap.5.title
	desc = flavor_kni_pap.5.desc

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	option = {
		name = flavor_kni_pap.5.a
		
		historical_option = yes

		scope:the_from = {
			set_variable = kni_accept
			every_province = {
				limit = {
					area = area:west_anatolia_area
				}
				change_province_owner = ROOT
			}
		}
	}
	option = {
		name = flavor_kni_pap.5.b
		
		add_prestige = prestige_mild_penalty
		scope:the_from = {
			set_variable = kni_deny
		}
	}

	after = {
		scope:the_from = { trigger_event_non_silently = flavor_kni_pap.6 }
	}
}
```