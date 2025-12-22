## flavor_ven.3 威尼斯与教廷关系

### 时间范围
- **事件窗口**：1450.1.1 - 1550.1.1
- **触发概率**：每月 10% 概率

### 触发条件
- 国家宗教为 **天主教**（`religion = religion:catholic`）
- 已通过 **宗教裁判所法律**（`has_law = inquisition_law`）

### 关键效果
- **选项 A**（历史选项）：
  - 解锁法律：**威尼斯与教廷关系法**（`venetian_papal_relation_law`）
  - 教廷国（PAP）对威尼斯增加 **威尼斯优先** 好感度修正（`ven_venetian_first`）
  - 添加政策：**威尼斯优先**（`policy:venetian_first`）

- **选项 B**：
  - 解锁法律：**威尼斯与教廷关系法**（`venetian_papal_relation_law`）
  - 教廷国（PAP）对威尼斯增加 **基督教优先** 好感度修正（`ven_christian_first`）
  - 添加政策：**基督教优先**（`policy:christian_first`）

### 背景介绍
在15至16世纪，威尼斯共和国作为地中海贸易强国，与罗马教廷的关系复杂而微妙。威尼斯虽为天主教国家，但其商业利益与政治独立常与教廷的宗教权威发生冲突。特别是在宗教裁判所制度确立后，威尼斯需要在维护自身商业特权与遵循教廷宗教政策之间做出选择。本事件反映了威尼斯如何通过立法调整与教廷的关系，平衡国家利益与宗教义务。

### 完整事件代码
```plaintext
flavor_ven.3 = {
	type = country_event
	title = flavor_ven.3.title
	desc = flavor_ven.3.desc

	fire_only_once = yes
	dynamic_historical_event = {
		tag = VEN
		from = 1450.1.1
		to = 1550.1.1
		monthly_chance = 10
	}

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
	}

	trigger = {
		religion = religion:catholic
		has_law = inquisition_law
	}

	option = {
		name = flavor_ven.3.a
		unlock_law_effect = { type = venetian_papal_relation_law }
		historical_option = yes
		c:PAP = {
			add_opinion = { target = root modifier = ven_venetian_first }
		}
		add_policy = policy:venetian_first
	}
	option = {
		name = flavor_ven.3.b
		unlock_law_effect = { type = venetian_papal_relation_law }
		c:PAP = {
			add_opinion = { target = root modifier = ven_christian_first }
		}
		add_policy = policy:christian_first
	}
}
```