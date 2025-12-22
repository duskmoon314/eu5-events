## flavor_tur.17 奥斯曼哈里发宣称

### 时间范围
**1400.1.1 - 1700.1.1** (每月 2% 概率)

### 触发条件
- 国家标签为 **TUR** (奥斯曼帝国)
- 国家宗教属于 **穆斯林宗教组**
- 同时拥有以下地区：
  - 开罗 (cairo)
  - 亚历山大 (alexandria)
  - 大马士革 (damascus)
  - 耶路撒冷 (jerusalem)
- 当前 **未处于战争状态**
- 国家 **拥有统治者**

### 关键效果
**选项：** `flavor_tur.17.a`
- 增加 **政府力量** (弱增益)
- 增加 **威望** (极大增益)
- 改变社会价值观：**神秘主义 vs 法学** 向 **右侧** (法学方向) 移动

### 背景介绍
该事件模拟了奥斯曼帝国在征服了包括开罗、亚历山大、大马士革和耶路撒冷在内的主要伊斯兰中心后，其苏丹对哈里发头衔的潜在宣称。历史上，控制这些圣地极大地增强了奥斯曼统治者在伊斯兰世界的宗教和政治权威，为其宣称哈里发地位（伊斯兰世界的最高领导权）提供了合法性基础。此事件反映了奥斯曼帝国从地区强国转变为逊尼派伊斯兰世界公认领袖的关键转折点。

### 完整事件代码
```txt
flavor_tur.17 = {
	hide_portraits = yes
	type = country_event
	title = flavor_tur.17.title
	desc = flavor_tur.17.desc


	fire_only_once = yes
	dynamic_historical_event = {
		tag = TUR
		from = 1400.1.1
		to = 1700.1.1
		monthly_chance = 2
	}

	trigger = {
		tag = TUR
		religion.group = religion_group:muslim
		owns = location:cairo
		owns = location:alexandria
		owns = location:damascus
		owns = location:jerusalem
		at_war = no

		has_ruler = yes
	}

	immediate = {

		root.ruler = { save_scope_as = ruler }
	}

	option = {
		name = flavor_tur.17.a
		add_government_power = government_power_weak_bonus
		add_prestige = prestige_extreme_bonus
		change_societal_value = { type = mysticism_vs_jurisprudence value = societal_value_move_to_right }
	}
}
```