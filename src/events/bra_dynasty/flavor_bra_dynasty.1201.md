## [flavor_bra_dynasty.1201] 霍亨索伦家族登场

**时间范围**  
事件为动态历史事件，无固定 `from` 和 `to` 日期。触发概率由游戏动态历史系统控制，无 `monthly_chance` 字段。

**触发条件**  
事件代码中未包含 `trigger` 字段，具体触发条件需参考游戏动态历史系统设定。

**关键效果**  
- **选项**：`flavor_bra_dynasty.1201.a`
  - 将角色 `hohenzollern_character` 移动至当前国家（`root`）
  - 设置 `hohenzollern_character` 为新统治者
  - 若当前国家为附属国，则宗主国取消其附属关系
  - 增加 `legitimacy_mild_bonus` 的合法性

**背景介绍**  
该事件涉及霍亨索伦家族成员登上某国统治地位。霍亨索伦家族是欧洲历史上具有重要影响力的王朝，曾统治勃兰登堡-普鲁士、德意志帝国等。事件可能模拟了该家族成员通过继承、选举或外部支持获得王位的历史情景，并伴随国家合法性提升及可能的独立进程。

**完整事件代码**  
```plaintext
flavor_bra_dynasty.1201 = {
	type = country_event
	title = flavor_bra_dynasty.1201.title
	image = "gfx/interface/illustrations/international_organization_types/hre.dds"
	illustration_tags = {
		10 = exterior
		10 = armed
	}
	desc = flavor_bra_dynasty.1201.desc

	option = {
		name = flavor_bra_dynasty.1201.a
		scope:hohenzollern_character = {
			move_country = root
		}
		set_new_ruler = scope:hohenzollern_character
		if = {
			limit = { is_subject = yes }
			overlord = {
				cancel_subject = root
			}
		}
		add_legitimacy = legitimacy_mild_bonus
	}
}
```