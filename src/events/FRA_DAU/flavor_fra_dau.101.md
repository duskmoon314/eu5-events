## flavor_fra_dau.101 维耶努瓦的出售

**时间范围**：1348年1月1日 - 1351年1月1日（每月 25% 概率）

**触发条件**：
- 国家处于和平状态（`at_war = no`）。
- 国家拥有统治者（`exists = ruler`）。
- 人物 `dau_humbert_ii_sancerre` 存在。
- 当前统治者是人物 `dau_humbert_ii_sancerre`。
- 国家 `FRA`（法国）存在。
- 国家 `FRA` 拥有统治者（`has_ruler = yes`）。

**关键效果**：
- **选项 A：向法国宫廷提出协议**
  - **历史选项**：是
  - AI 选择权重：95%
  - 效果：对目标国家（法国）设置变量 `sale_of_viennois_offer = 1`。
- **选项 B：我们绝不会出卖我们的独立！**
  - AI 选择权重：5%
  - 效果：获得大量威望（`prestige_severe_bonus`），并增加巨额通货膨胀（`inflation_extreme_penalty`）。

**背景介绍**：
该事件模拟了14世纪中叶，多菲内（Dauphiné）的统治者洪贝尔二世（Humbert II）面临财政困境，考虑将其领地维耶努瓦（Viennois）出售给法国王室的历史抉择。洪贝尔二世统治后期，因战争和奢侈开支导致国库空虚，最终在1349年将多菲内卖给了法国国王腓力六世之子，即后来的法国王太子，这为多菲内并入法国王室领地铺平了道路。

**完整事件代码**：
```pdx
flavor_fra_dau.101 = { # The Sale of Viennois # For Viennois
    type = country_event
    title = flavor_fra_dau.101.title
    desc = flavor_fra_dau.101.desc

    fire_only_once = yes
    dynamic_historical_event = {
        tag = DAU
        from = 1348.1.1 
        to = 1351.1.1 
        monthly_chance = 25
    }


    trigger = {
        at_war = no
        exists = ruler
        exists = character:dau_humbert_ii_sancerre
        ruler = character:dau_humbert_ii_sancerre
        country_exists = c:FRA
        c:FRA = {
            has_ruler = yes
        }
    }

	illustration_tags = {
		10 = regular
		10 = interior
	}	

    immediate = {
        event_illustration_estate_effect = { foreground = estate_type:burghers_estate background = estate_type:burghers_estate }
        ruler ?= {
            save_scope_as = scope_rule_dau
        }
        c:FRA = {
            save_scope_as = target_country
            ruler ?= {
                save_scope_as = scope_rule_fra
            }
        }
    }
    

    option = { # Offer the agreement to the French Court
        name = flavor_fra_dau.101.a    
        historical_option = yes        
        ai_chance = {
            base = 95
        }            
        custom_tooltip = dau_sale_of_viennois_tt    
        scope:target_country = {
            set_variable = { name = sale_of_viennois_offer value = 1 }            
        }
    }
    option = { # We will never sell out our independence!
        name = flavor_fra_dau.101.b
        ai_chance = {
            base = 5
        }            
        add_prestige = prestige_severe_bonus
        add_inflation = inflation_extreme_penalty        
    }
}
```