## [flavor_lit.7] 教皇获知改宗消息——无论真假

### 时间范围
- **事件类型**：一次性国家事件 (`fire_only_once = yes`)
- **触发概率**：无明确每月概率 (`monthly_chance`)，为一次性触发事件

### 触发条件
- 事件代码中未明确列出 `trigger` 字段，因此无具体触发条件。该事件可能由其他机制或脚本直接调用。

### 关键效果
**选项：**
- **`flavor_lit.7.a`**
  - 显示自定义提示文本 `lit_conversion.7_tt`（具体效果取决于提示文本内容）。

### 背景介绍
此事件涉及立陶宛大公国（LIT）的宗教状况被通报给教皇。根据描述文本的不同触发条件，事件可能反映两种情况：一是立陶宛统治者表面上皈依基督教以获取政治合法性，但私下可能仍保持异教传统；二是其改宗行为被正式认可。这映射了14-15世纪立陶宛在基督教化过程中与罗马教廷复杂的外交和宗教互动，统治者常利用改宗作为巩固权力、获取国际承认或换取军事支持的手段。

### 完整事件代码
```plaintext
flavor_lit.7 = {	#Pope Informed about Conversion - Legitimate or Otherwise
	type = country_event

	title = flavor_lit.7.title
	desc = {
		first_valid = {
			triggered_desc = {
				trigger = {
					c:LIT = { has_variable = lit_stayed_pagan_variable }
				}
				desc = flavor_lit.7.desc.a
			}
			triggered_desc = {
				desc = flavor_lit.7.desc.b
			}
		}
	}

	fire_only_once = yes

	illustration_tags = {
        10 = regular
        10 = interior
    }

	immediate = {
		event_illustration_estate_effect = { foreground = estate_type:nobles_estate background = estate_type:nobles_estate }
	}

	option = {
		name = flavor_lit.7.a

		custom_tooltip = lit_conversion.7_tt
	}
}
```