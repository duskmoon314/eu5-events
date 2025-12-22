## flavor_tur.2 奥斯曼和解条约

**时间范围**  
无具体 `from` 和 `to` 日期，无 `monthly_chance` 概率。

**触发条件**  
无 `trigger` 字段，事件由其他事件或条件直接调用。

**关键效果**  
- **选项 A (历史选项)**：  
  触发条件：拥有变量 `full_reconciliation`。  
  效果：奥斯曼帝国（TUR）对事件发起国增加“完全和解”意见修正，并静默触发事件 `flavor_tur.3`。

- **选项 B**：  
  触发条件：拥有变量 `moderate_treaty`。  
  效果：奥斯曼帝国（TUR）对事件发起国增加“适度条约”意见修正，并静默触发事件 `flavor_tur.3`。

- **选项 C**：  
  效果：增加少量威望（`prestige_weak_bonus`），移除变量 `full_reconciliation` 和 `moderate_treaty`，并静默触发事件 `flavor_tur.4`。

**背景介绍**  
该事件涉及奥斯曼帝国与另一国家之间的外交和解或条约谈判。根据玩家之前的选择（通过变量记录），事件提供了三种不同的处理方式：达成完全和解、签订适度条约，或拒绝和解并转向其他外交途径。

**完整事件代码**
```pdx
flavor_tur.2 = {
	type = country_event
	title = flavor_tur.2.title
	desc = flavor_tur.2.desc

	historical_info = flavor_tur.2.historical_info

	immediate = {
		c:TUR = {
			save_scope_as = ottomans
		}
	}

	option = {
		name = flavor_tur.2.a
		historical_option = yes
		trigger = {
			has_variable = full_reconciliation
		}
		c:TUR = {
			add_opinion = { target = root modifier = full_reconciliation }
			trigger_event_silently = { id = flavor_tur.3 }
		}
	}
	option = {
		name = flavor_tur.2.b
		trigger = {
			has_variable = moderate_treaty
		}
		c:TUR = {
			add_opinion = { target = root modifier = moderate_treaty }
			trigger_event_silently = { id = flavor_tur.3 }
		}
	}
	option = {
		name = flavor_tur.2.c
		add_prestige = prestige_weak_bonus
		remove_variable = full_reconciliation
		remove_variable = moderate_treaty
		c:TUR = {
			trigger_event_silently = { id = flavor_tur.4 }
		}
	}
}
```