## flavor_dan.9 斯卡讷鲱鱼市场终结

**时间范围**：1500.8.1-1500.10.31（每年8月至10月，仅触发一次）

**触发概率**：每月概率触发（具体概率未在代码中明确，需参考游戏基础设置）

**触发条件**：
- 当前年份 ≥ 1500年
- 当前月份为8月、9月或10月
- 国家拥有马尔默（malmo）地区
- 马尔默地区具有“斯卡讷鲱鱼市场”（skane_herring_market）修正
- 马尔默地区的资源生产工人数量 ≥ 5

**关键效果**：
- **唯一选项**（无`historical_option`标记）：
  - 移除马尔默地区的“斯卡讷鲱鱼市场”修正
  - 国家威望小幅下降（`prestige_mild_penalty`）
  - 市民阶层（burghers_estate）满意度小幅下降（`estate_satisfaction_mild_penalty`）

**背景介绍**：
斯卡讷鲱鱼市场是中世纪晚期至近代早期北欧最重要的渔业贸易中心之一，位于厄勒海峡沿岸的马尔默地区。每年夏秋之际，大量渔船在此聚集，形成繁荣的鲱鱼捕捞与交易市场。该市场的运作深刻影响了丹麦王国的经济与市民阶层的利益。进入16世纪，由于渔业资源变化、贸易路线转移或地方治理调整，这一持续数百年的季节性市场传统最终走向衰落。

**完整事件代码**：
```pdx
flavor_dan.9 = { #Skane Fish Market comes to an end
	type = country_event
	title = flavor_dan.9.title
	desc = flavor_dan.9.desc

	fire_only_once = yes

	illustration_tags = {
		10 = angry
		10 = exterior
	}

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
	}

	trigger = {
		current_year >= 1500
		current_month > 7
		current_month < 11
		owns = location:malmo
		location:malmo = {
			has_location_modifier = skane_herring_market
			rgo_workers >= 5
		}
	}

	option = {
		name = flavor_dan.9.a
		location:malmo = {
			remove_location_modifier = skane_herring_market
		}
		add_prestige = prestige_mild_penalty
		add_estate_satisfaction = { type = estate_type:burghers_estate value = estate_satisfaction_mild_penalty }
	}
}
```