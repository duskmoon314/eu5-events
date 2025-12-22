## [flavor_cas.2606] 美国独立战争 - 西班牙

### 时间范围
- **事件类型**：一次性事件（`fire_only_once = yes`）
- **触发时间**：无明确 `from` 和 `to` 日期限制，但为一次性触发
- **触发概率**：无 `monthly_chance` 设置，触发依赖条件满足

### 触发条件
- **事件类型**：国家事件（`type = country_event`）
- **唯一性**：仅触发一次（`fire_only_once = yes`）
- **具体条件**：代码中未明确给出 `trigger` 字段，触发条件需参考游戏内其他关联设置或默认历史条件

### 关键效果
**选项：flavor_cas.2605.a**（注：选项名称引用自 `flavor_cas.2605`，可能为关联事件）
- **稳定性影响**：增加轻度稳定性惩罚（`add_stability = stability_mild_penalty`）
- **社会价值观调整**：将“好战 vs 和解”社会价值观向左移动（趋向好战方向）（`change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_move_to_left }`）

### 背景介绍
该事件关联美国独立战争期间西班牙的立场与反应。作为欧洲殖民大国，西班牙在北美独立战争中面临外交与战略抉择：是支持英国维持殖民秩序，还是暗中或公开援助北美殖民地以削弱英国势力。事件反映了西班牙王室在当时国际局势下的权衡，以及其内部对战争态度的分歧，最终选择可能影响国家稳定性与社会思潮的走向。

### 完整事件代码
```plaintext
flavor_cas.2606 = { #American Wars of Independence - Spain
	fire_only_once = yes
	type = country_event
	title = flavor_cas.2606.title
	desc = flavor_cas.2606.desc

	historical_info = flavor_cas.2605.historical_info

	option = {
		name = flavor_cas.2605.a
		add_stability = stability_mild_penalty
		change_societal_value = { type = belligerent_vs_conciliatory value = societal_value_move_to_left }
	}
}
```