## flavor_byz.19 拜占庭对阿凯亚公国的领土主张

### 时间范围
- **事件窗口**：1340年1月1日 - 1400年1月1日
- **触发概率**：每月 5% 概率

### 触发条件
- 国家 `BYZ`（拜占庭帝国）必须满足以下条件：
  - 国家 `ACH`（阿凯亚公国）**不是**附庸国。
  - 国家 `ACH` 在 `balkan_region`（巴尔干地区）拥有存在度。

### 关键效果
- **选项名称**：`flavor_byz.19.a`
- **效果**：
  - 向 `BYZ`（拜占庭帝国）添加一个针对 `ACH`（阿凯亚公国）的宣战理由。
  - **宣战理由类型**：`casus_belli:cb_conquer_province`（征服省份）。
  - **目标省份**：`ACH` 首都所在的省份。

### 背景介绍
此事件模拟了14世纪中后期，拜占庭帝国与位于伯罗奔尼撒半岛的拉丁国家——阿凯亚公国之间的领土争端。随着拜占庭帝国在巴尔干地区影响力的恢复，帝国寻求收复历史上属于其核心领土的希腊地区。当独立的阿凯亚公国在巴尔干地区保有势力时，拜占庭便获得了对其首都提出领土主张的契机，这为帝国发动旨在收复失地的军事行动提供了法理依据。

### 完整事件代码
```plaintext
flavor_byz.19 = {
	type = country_event
	title = flavor_byz.19.title
	desc = flavor_byz.19.desc

	illustration_tags = {
		10 = armed
		10 = exterior
	}

	fire_only_once = yes

	dynamic_historical_event = {
		tag = BYZ
		from = 1340.1.1
		to = 1400.1.1
		monthly_chance = 5
	}

	trigger = {
		c:ACH ?= {
			is_subject = no
			has_presence_in = region:balkan_region
		}
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:peasants_estate }
		c:ACH = {
			save_scope_as = target_country
			capital = {
				save_scope_as = target_location
			}
		}
	}

	option = {
		name = flavor_byz.19.a

		add_casus_belli = {
			target = scope:target_country
			type = casus_belli:cb_conquer_province
			province = scope:target_location.province
		}
	}
}
```