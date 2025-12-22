## flavor_ven.17 威尼斯宗教与商业阶层的平衡

### 时间范围
- **触发窗口**：1550.1.1 - 1580.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- **国家**：必须为威尼斯（VEN）
- **其他**：该事件为动态历史事件，仅会触发一次（`fire_only_once = yes`）

### 关键效果
- **选项 A（历史选项）**：
  - 增加神职人员阶层（clergy_estate）满意度（`estate_satisfaction_mild_bonus`）
  - 降低市民阶层（burghers_estate）满意度（`estate_satisfaction_mild_penalty`）
- **选项 B**：
  - 降低神职人员阶层（clergy_estate）满意度（`estate_satisfaction_mild_penalty`）
  - 增加市民阶层（burghers_estate）满意度（`estate_satisfaction_mild_bonus`）

### 背景介绍
在16世纪中后期，威尼斯共和国面临着内部社会结构的微妙平衡问题。作为地中海贸易的霸主，其繁荣依赖于市民（商人）阶层的经济活动，而传统的天主教神职人员阶层在社会与道德领域仍具有重要影响力。此事件反映了威尼斯统治者在特定历史时期（约1550-1580年间）可能面临的一个典型抉择：是倾向于支持维护传统宗教权威与社会稳定的神职人员，还是更偏向于推动商业活力与经济发展的市民阶层。这个决策将直接影响国内两大关键利益集团的忠诚度与满意度。

### 完整事件代码
```pdx
flavor_ven.17 = {
	type = country_event
	title = flavor_ven.17.title
	desc = flavor_ven.17.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1550.1.1
		to = 1580.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	option = {
		name = flavor_ven.17.a
		historical_option = yes
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_bonus }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
	}
	option = {
		name = flavor_ven.17.b
		add_estate_satisfaction = { type = estate_type:clergy_estate value = estate_satisfaction_mild_penalty }
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_bonus }
	}
}
```