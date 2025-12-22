## [flavor_flo.54] 银行倒闭——以严重外交声誉惩罚为代价拒绝偿还贷款的机会

**时间范围**  
无明确 `from` 和 `to` 日期限制，事件通过其他机制触发。

**触发条件**  
事件代码中未定义 `trigger` 字段，具体触发机制需参考游戏其他逻辑。

**关键效果**
*   **选项 A：`flavor_flo.54.a`**
    *   为国家添加一个名为 `flo_lack_of_financial_credibility` 的修正，持续 **40 年**。该修正的效果规模（`size`）基于一个名为 `loan_tally` 的本地变量值乘以 **0.005** 计算得出。
    *   对于国家持有的每一笔贷款，如果其所有者（`owner`）在 `banking_country_list` 列表中，则 **取消（`cancel_loan`）** 该笔贷款。
*   **选项 B：`flavor_flo.54.b`**
    *   为国家增加 **1** 名外交官（`add_diplomats = 1`）。

**背景介绍**  
此事件模拟了历史上国家或君主在面临巨额债务压力时可能做出的极端选择：公开拒绝偿还贷款，尤其是向主要金融中心（银行国家）的借款。虽然这能立即解除债务负担，但会严重损害国家在国际金融市场和外交领域的信誉，导致长期的经济与外交孤立。另一个选项则代表了维持信用、通过外交手段处理危机的传统路径。

**完整事件代码**
```plaintext
flavor_flo.54 = { # Fall of the Banks - opportunity not to repay the loans at a stark diplomatic reputation penalty
	type = country_event
	title = flavor_flo.54.title
	desc = flavor_flo.54.desc
	historical_info = flavor_flo.54.historical_info
	
	illustration_tags = {
        10 = regular
        10 = interior
    }
	
	immediate = {
		tally_cost_of_loans = yes
		scope:target_country ?= {
			capital ?= {
				save_scope_as = target_location
			}
		}
	}

	option = {
		name = flavor_flo.54.a

		add_country_modifier = {
			modifier = flo_lack_of_financial_credibility
			years = 40
			size = {
				value = local_var:loan_tally
				multiply = 0.005
			}
		}
		every_loan = {
			limit = {
				owner ?= {
					is_in_list = banking_country_list
				}
			}
			cancel_loan = this
		}
	}
	option = {
		name = flavor_flo.54.b

		add_diplomats = 1
	}
}
```