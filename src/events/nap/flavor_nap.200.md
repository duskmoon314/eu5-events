## flavor_nap.200 罗伯特的遗嘱

### 时间范围
- **触发窗口**：1337年1月1日 - 1340年1月1日
- **触发概率**：每月 50% 概率

### 触发条件
- 角色 `nap_giovanna_i_anjou`（乔瓦娜一世·安茹）必须存活。
- 当前统治者必须是角色 `nap_robert_i_anjou`（罗伯特一世·安茹）。

### 关键效果
**选项 A**
- **名称**：`flavor_nap.200.a`
- **历史选项**：是
- **核心效果**：
  - 将继承法改为 `cognatic_primogeniture`（男女均等的长子继承制）。
  - 国家 `HUN` 对事件触发国添加 `opinion_backward_monarch`（守旧君主）观点修正。
  - 如果事件触发国属于某个国际组织，则该组织的所有成员将在20天后静默触发事件 `flavor_nap.201`。

**选项 B**
- **名称**：`flavor_nap.200.b`
- **核心效果**：
  - 为 `estate_type:nobles_estate`（贵族阶层）添加 `estate_satisfaction_severe_penalty`（阶层满意度严重惩罚）。
  - 国家 `HUN` 对事件触发国添加 `opinion_supportive_monarch`（支持性君主）观点修正。

### 背景介绍
1337年至1340年间，那不勒斯王国正处于安茹王朝统治的关键时期。国王罗伯特一世（又称“智者罗伯特”）年事已高，其继承人问题成为宫廷内外关注的焦点。他的孙女乔瓦娜被指定为继承人，但这一决定面临着来自国内贵族阶层以及外部势力（如匈牙利王国）的压力。此事件模拟了罗伯特一世临终前关于王位继承安排的抉择，其决定将深刻影响那不勒斯未来的政治稳定、贵族忠诚度以及与邻国的关系。

### 完整事件代码
```pdx
flavor_nap.200 = { #The Will of Robert
	type = country_event

	title = flavor_nap.200.title
	desc = flavor_nap.200.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = NAP
		from = 1337.1.1
		to = 1340.1.1
		monthly_chance = 50
	}

	trigger = {
		character:nap_giovanna_i_anjou = {
			is_alive = yes
		}
		ruler ?= character:nap_robert_i_anjou
	}
	
	illustration_tags = {
        10 = angry
        10 = interior
    }
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		location:naples = {
			save_scope_as = target_location
		}
		character:nap_giovanna_i_anjou = {
			save_scope_as = alternative_heir
		}
		character:nap_robert_i_anjou = {
			save_scope_as = target_character
		}
	}


	option = {
		name = flavor_nap.200.a
		historical_option = yes
		change_heir_selection = heir_selection:cognatic_primogeniture
		c:HUN = {
			add_opinion = { target = root modifier = opinion_backward_monarch }
		}
        union ?= {
            every_international_organization_member = {
				trigger_event_silently = { id = flavor_nap.201  days = 20 }
			}
		}
	}
	option = {
		name = flavor_nap.200.b
		add_estate_satisfaction = { type = estate_type:nobles_estate value = estate_satisfaction_severe_penalty }
		c:HUN = {
			add_opinion = { target = root modifier = opinion_supportive_monarch }
		}
	}

}
```