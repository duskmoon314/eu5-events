## flavor_gen.4 热那亚贸易争端

### 时间范围
- 无明确 `from` 和 `to` 日期限制。
- 无 `monthly_chance` 字段，触发机制依赖其他条件。

### 触发条件
- 事件类型：国家事件。
- 触发条件未在代码中直接给出，需由游戏引擎根据其他逻辑判定。

### 关键效果
**选项 A：拒绝贸易请求**
- 名称：`flavor_gen.4.a`
- **历史选项**：是
- 效果：
  - 热那亚（GEN）对事件触发国（root）添加观点修正 `gen_trade_access_denied`。
  - 隐藏效果：32天后静默触发事件 `flavor_gen.5`。
  - 如果存在 `target_location`（在克里米亚地区随机选择），则事件触发国获得针对热那亚的宣战理由：征服省份（`casus_belli:cb_conquer_province`），目标省份为 `target_location`。

**选项 B：允许贸易请求**
- 名称：`flavor_gen.4.b`
- 自定义提示：`flavor_gen.4.b.tt`
- 效果：
  - 热那亚（GEN）对事件触发国（root）添加观点修正 `gen_trade_given`。
  - 32天后静默触发事件 `flavor_gen.6`。

### 背景介绍
热那亚共和国是地中海贸易的重要参与者，尤其在黑海地区拥有广泛的商业网络和殖民地。本事件模拟了热那亚与周边势力（可能是克里米亚汗国或其他地区强权）在克里米亚地区贸易特权上的潜在冲突。一方可能要求限制或进入热那亚的贸易据点，而热那亚的回应将直接影响双方的外交关系，甚至可能引发领土争端。

### 完整事件代码
```plaintext
flavor_gen.4 = {
	type = country_event
	title = flavor_gen.4.title
	desc = flavor_gen.4.desc
	illustration_tags = {
		10 = regular
		10 = interior
	}
	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
		c:GEN = {
			random_owned_location = {
				limit = {
					area = area:crimea_area
				}
				save_scope_as = target_location
			}
		}
	}
	
	option = {
		name = flavor_gen.4.a
		historical_option = yes
		c:GEN = {
			add_opinion = { target = root modifier = gen_trade_access_denied }
			hidden_effect = {
				trigger_event_silently = { id = flavor_gen.5 days = 32 }
			}
		}
		if = {
			limit = {
				exists = scope:target_location
			}
			add_casus_belli =  { type = casus_belli:cb_conquer_province province = scope:target_location.province target = c:GEN }
		}
	}
	option = {
		name = flavor_gen.4.b
		custom_tooltip = flavor_gen.4.b.tt
		c:GEN = {
			add_opinion = { target = root modifier = gen_trade_given }
			trigger_event_silently = { id = flavor_gen.6 days = 32 }
		}
	}
}
```