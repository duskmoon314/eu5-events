## [flavor_swe_teu.4] 海盗生涯

### 时间范围
- **起始日期**：未指定（`from` 字段缺失）
- **结束日期**：未指定（`to` 字段缺失）
- **触发概率**：未指定（`monthly_chance` 字段缺失）

### 触发条件
- **触发条件**：未指定（`trigger` 字段缺失）

### 关键效果
- **选项 A**：`flavor_swe_teu.4.a`
  - **效果**：
    - 增加水手：基于国家每月水手收入（`root.monthly_sailors`）的 3 倍，最低增加 1 点
    - 增加金钱：100 至 300 金币
    - 增加威望：获得 `prestige_severe_bonus` 级别的威望
    - 在首都（`capital`）投下“对抗性炸弹”：应用 `antagonism_embraced_piracy` 修正

### 背景介绍
该事件描述了国家选择拥抱海盗生涯的决策。通过接纳海盗行为，国家能够迅速获得水手、金钱和威望，但也会在首都地区引发对抗性反应，可能影响与邻国的关系或内部稳定。这反映了历史上某些国家或地区在特定时期利用海盗活动补充资源，但同时承担外交与声誉风险的策略。

### 完整事件代码
```plaintext
flavor_swe_teu.4 = {
	type = country_event
	title = flavor_swe_teu.4.title
	desc = flavor_swe_teu.4.desc

	#A Pirate's life for me!
	option = {
		name = flavor_swe_teu.4.a

		add_sailors = { value = root.monthly_sailors multiply = 3 min = 1 }
		add_gold = { 100 300 }
		add_prestige = prestige_severe_bonus
		drop_antagonism_bomb = {
			target = capital
			modifier = antagonism_embraced_piracy
		}
	}
}
```