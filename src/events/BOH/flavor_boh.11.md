## [flavor_boh.11] 波希米亚与教廷和解

### 时间范围
- 事件未指定具体 `from` 和 `to` 日期，因此无固定时间范围。
- 事件未指定 `monthly_chance`，因此无固定月度触发概率。

### 触发条件
- 事件代码中未包含 `trigger` 字段，因此无明确的游戏内触发条件。该事件可能由其他脚本或条件间接触发。

### 关键效果
- **选项 A** (`flavor_boh.11.a`)：
  - 教廷国 (`c:PAP`) 对事件所属国家（波希米亚）增加一个名为 `boh_papal_reconciled` 的意见修正。

### 背景介绍
此事件描述了波希米亚王国与罗马教廷之间达成某种和解或协议的历史时刻。在中世纪晚期至近代早期，波希米亚地区（尤其是胡斯战争后）与天主教会的关系复杂且时常紧张。此类和解事件可能标志着宗教冲突的缓和、政治妥协的达成，或是波希米亚统治者为了巩固国内统治或获取国际承认而采取的外交举措。

### 完整事件代码
```plaintext
flavor_boh.11 = {
	type = country_event
	title = flavor_boh.11.title
	desc = flavor_boh.11.desc
	
	illustration_tags = {
        10 = regular
        10 = interior
    }
	
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:clergy_estate background = estate_type:clergy_estate }
		ruler ?= { save_scope_as = target_character }
	}

	option = {
		name = flavor_boh.11.a
		c:PAP = {
			add_opinion = { target = root modifier = boh_papal_reconciled }
		}
	}
}
```