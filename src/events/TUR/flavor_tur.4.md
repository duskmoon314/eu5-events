## flavor_tur.4 事件名（待本地化）

**时间范围**  
事件未指定 `from` 和 `to` 日期，也未指定 `monthly_chance`，因此为静态事件，需通过特定条件触发。

**触发条件**  
事件代码中未定义 `trigger` 字段，触发条件需参考游戏内其他机制或事件链。

**关键效果**  
- **选项**：`flavor_tur.4.a`（选项名待本地化）
  - 效果：对目标 `scope:persia` 添加宣战理由（`casus_belli`），类型为 `cb_insulted_us`（“侮辱我国”类宣战理由）。

**背景介绍**  
该事件涉及奥斯曼帝国（TUR）与波斯（Persia）之间的外交或军事紧张局势。事件描述（`desc`）和选项文本（`name`）的具体内容需依赖游戏本地化文件。从效果推断，可能反映了历史上两国因领土、宗教或外交侮辱引发的冲突，为玩家提供了对波斯采取军事行动的直接理由。

**完整事件代码**
```plaintext
flavor_tur.4 = {
	type = country_event
	title = flavor_tur.4.title
	desc = flavor_tur.4.desc

	historical_info = flavor_tur.4.historical_info

	option = {
		name = flavor_tur.4.a
		add_casus_belli = {	target = scope:persia	type = casus_belli:cb_insulted_us	}
	}
}
```