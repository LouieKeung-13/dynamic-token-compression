# -*- coding: utf-8 -*-
"""Generate PDF report - UK Pet Supplies E-Commerce Market HV Analysis."""
from fpdf import FPDF

class ReportPDF(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.add_font('Arial', '', 'C:/Windows/Fonts/arial.ttf')
        self.add_font('Arial', 'B', 'C:/Windows/Fonts/arialbd.ttf')
        self.add_font('SimHei', '', 'C:/Windows/Fonts/simhei.ttf')
        self.add_font('NotoSans', '', 'C:/Windows/Fonts/NotoSansSC-VF.ttf')
        self.set_auto_page_break(True, 22)
        self.COLOR_DARK = (30, 60, 120)
        self.COLOR_BODY = (40, 40, 40)
        self.COLOR_SUB = (60, 60, 60)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font('Arial', '', 7)
        self.set_text_color(140, 140, 140)
        self.cell(0, 5, 'UK Pet Supplies E-Commerce Report  |  Confidential', align='L')
        self.cell(0, 5, f'Page {self.page_no()}', align='R', new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(200, 200, 200)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)

    def footer(self):
        if self.page_no() > 1:
            self.set_y(-15)
            self.set_font('Arial', '', 6)
            self.set_text_color(160, 160, 160)
            self.cell(0, 10, '(c) 2026 LouieKeung. Confidential.', align='R')

    def title_page(self):
        self.add_page()
        self.ln(35)
        self.set_font('SimHei', '', 28)
        self.set_text_color(*self.COLOR_DARK)
        self.multi_cell(0, 14, '英国宠物用品跨境电商市场\n横纵分析深度报告', align='C')
        self.ln(6)
        self.set_font('Arial', '', 13)
        self.set_text_color(90, 90, 90)
        self.multi_cell(0, 8, 'Horizontal-Vertical Analysis on UK Pet Supplies\nCross-Border E-Commerce Market', align='C')
        self.ln(10)
        self.set_draw_color(*self.COLOR_DARK)
        self.set_line_width(0.4)
        mid = self.w / 2
        self.line(mid - 35, self.get_y(), mid + 35, self.get_y())
        self.ln(12)
        info = [
            'Author: LouieKeung',
            'Date: June 3, 2026',
            'Framework: HV-Analysis (Horizontal-Vertical)',
            'Classification: Confidential - Strategic Use Only',
        ]
        self.set_font('Arial', '', 11)
        self.set_text_color(70, 70, 70)
        for line in info:
            self.cell(0, 8, line, align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(18)
        self.set_font('Arial', '', 7)
        self.set_text_color(130, 130, 130)
        self.multi_cell(0, 4,
            'DISCLAIMER: This report is based on publicly available data and industry analysis as of June 2026. '
            'It does not constitute legal, tax, or investment advice. Market data estimated from third-party sources. '
            'Consult professional advisors before market entry.', align='C')

    def ch(self, text):
        """Chapter title"""
        self.ln(6)
        self.set_font('SimHei', '', 17)
        self.set_text_color(*self.COLOR_DARK)
        self.multi_cell(0, 9, text, align='L')
        self.set_draw_color(*self.COLOR_DARK)
        self.set_line_width(0.3)
        self.line(self.l_margin, self.get_y() + 1, self.w - self.r_margin, self.get_y() + 1)
        self.ln(5)

    def sh(self, text):
        """Section title"""
        self.ln(3)
        self.set_font('SimHei', '', 13)
        self.set_text_color(55, 55, 55)
        self.multi_cell(0, 7, text, align='L')
        self.ln(1)

    def sb(self, text):
        """Sub-section title"""
        self.ln(2)
        self.set_font('SimHei', '', 11)
        self.set_text_color(75, 75, 75)
        self.multi_cell(0, 6, text, align='L')
        self.ln(1)

    def p(self, text):
        """Body paragraph"""
        self.set_font('NotoSans', '', 9.5)
        self.set_text_color(*self.COLOR_BODY)
        self.multi_cell(self.w - self.l_margin - self.r_margin, 5.8, text, align='L')
        self.ln(1)

    def b(self, text):
        """Bold text"""
        self.set_font('SimHei', '', 10)
        self.set_text_color(*self.COLOR_BODY)
        self.multi_cell(self.w - self.l_margin - self.r_margin, 5.8, text, align='L')

    def bullet(self, text):
        self.set_font('Arial', '', 9.5)
        self.set_text_color(*self.COLOR_BODY)
        self.cell(6, 5.8, chr(8226))
        self.set_font('NotoSans', '', 9.5)
        self.multi_cell(self.w - self.l_margin - self.r_margin - 6, 5.8, text, align='L')

    def table(self, headers, rows, col_widths):
        available = self.w - self.l_margin - self.r_margin
        scaled = [available * w / sum(col_widths) for w in col_widths]
        
        def print_header():
            self.set_font('SimHei', '', 7.5)
            self.set_fill_color(*self.COLOR_DARK)
            self.set_text_color(255, 255, 255)
            for i, h in enumerate(headers):
                self.cell(scaled[i], 7, '  ' + h, border=1, fill=True)
            self.ln()
        
        print_header()
        
        for ri, row in enumerate(rows):
            if ri % 2 == 0:
                self.set_fill_color(242, 245, 250)
            else:
                self.set_fill_color(255, 255, 255)
            
            if self.get_y() > 250:
                self.add_page()
                print_header()
                if ri % 2 == 0:
                    self.set_fill_color(242, 245, 250)
                else:
                    self.set_fill_color(255, 255, 255)
            
            self.set_font('NotoSans', '', 7.5)
            self.set_text_color(55, 55, 55)
            row_h = 6.5
            for i, cell in enumerate(row):
                self.cell(scaled[i], row_h, '  ' + str(cell), border=1, fill=True)
            self.ln()
        self.ln(3)

    def box(self, title, text):
        self.ln(2)
        bw = self.w - self.l_margin - self.r_margin
        bx = self.l_margin
        y0 = self.get_y()
        
        if y0 + 25 > self.h - 22:
            self.add_page()
            y0 = self.get_y()
        
        self.set_fill_color(30, 60, 120)
        self.set_text_color(255, 255, 255)
        self.set_font('SimHei', '', 9)
        self.set_xy(bx, y0)
        self.cell(bw, 7, f'  {title}', fill=True)
        
        self.set_xy(bx + 2, y0 + 8)
        self.set_font('NotoSans', '', 9)
        self.set_text_color(*self.COLOR_BODY)
        self.multi_cell(bw - 4, 5.5, text, align='L')
        self.set_y(self.get_y() + 4)


def build():
    pdf = ReportPDF()
    
    # ---- TITLE ----
    pdf.title_page()
    
    # ---- TOC ----
    pdf.add_page()
    pdf.ch('Contents / 目录')
    toc = [
        ('1.', 'Research Overview / 研究概要'),
        ('2.', 'Vertical Analysis: Market Evolution / 纵向分析'),
        ('  2.1', 'Market Phases / 三阶段演进'),
        ('  2.2', 'Consumer Profile / 消费画像'),
        ('  2.3', 'Category Trends & Seasonality / 品类季节波动'),
        ('3.', 'Horizontal Analysis: Amazon UK Competition / 横向分析'),
        ('  3.1', 'Top 20 Competitor Landscape / 竞品全景'),
        ('  3.2', 'Competitive Depth / 竞争深度'),
        ('  3.3', 'Brand Moat Assessment / 护城河评估'),
        ('  3.4', 'New Brand Case Studies / 新品牌实证'),
        ('  3.5', 'Failure Analysis / 失败启示录'),
        ('4.', 'Cross Analysis: Strategy / 交叉洞察'),
        ('  4.1', 'Blue Ocean Matrix / 蓝海窗口矩阵'),
        ('  4.2', 'Strategic Pathway / 战略路径'),
        ('  4.3', 'Multi-Platform Strategy / 多平台策略'),
        ('  4.4', 'Regulatory & Compliance / 合规要求'),
        ('  4.5', 'Risk Assessment / 风险评估'),
        ('5.', 'Appendix / 附录'),
    ]
    for num, title in toc:
        indent = 4 if num.startswith('  ') else 0
        is_main = not num.startswith('  ')
        pdf.set_font('Arial', 'B' if is_main else '', 11 if is_main else 9)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(indent, 7, '')
        pdf.cell(12, 7, num.strip())
        pdf.set_font('NotoSans', '', 11 if is_main else 9)
        pdf.cell(0, 7, title, new_x="LMARGIN", new_y="NEXT")
    
    # ==== CH1: OVERVIEW ====
    pdf.add_page()
    pdf.ch('1. Research Overview / 研究概要')
    pdf.sh('1.1 Research Background')
    pdf.p('本报告为"手握区域垄断权的品牌工厂切入英国宠物用品跨境电商"提供地面情报层支撑，与已完成的战略推演报告（顶层架构设计）拼合成完整作战方案。')
    
    pdf.box('Core Advantage / 核心优势',
        '我方拥有某宠物品牌在英国的绝对区域垄断权。任何人在英国市场销售该品牌产品，都必须经过我方授权或供货。这赋予我们三重优势：渠道控制权 + 定价权 + 品牌保护能力。')
    
    pdf.sh('1.2 Research Methodology')
    pdf.p('采用横纵分析法（HV-Analysis）。纵向轴追踪英国宠物用品电商市场从2015至今的演进脉络，识别关键转折点与驱动力。横向轴对Amazon UK宠物用品Top 20进行多维度拆解对比（品牌定位、定价区间、评论质量、A+ Content水平、供应链模式）。交叉网格寻找"蓝海机会 x 时间窗口"的最优组合。')
    
    pdf.sh('1.3 Key Findings at a Glance')
    pdf.table(['Dimension', 'Key Finding'], [
        ['Market Size', 'UK pet market ~GBP 12B (2024); e-com penetration rising rapidly'],
        ['Competition Intensity', 'Food/Litter = Red Ocean; Smart Tech/Supplements/Eco-Toys = Blue Ocean'],
        ['Top 3 Corps', 'Mars + Nestle + JM Smucker control ~90% pet food; supplies market fragmented'],
        ['Consumer Profile', '63% households have pets; Millennials primary; GBP 50-120/mo spend'],
        ['Best Entry Window', 'Pet supplements + eco accessories: Now-2027; smart tech: Now-2028'],
        ['Compliance Cost', 'Non-food: GBP 2K-6K startup; Food/supplements: GBP 8K-25K startup'],
    ], [44, 126])
    
    # ==== CH2: VERTICAL ANALYSIS ====
    pdf.add_page()
    pdf.ch('2. Vertical Analysis: Market Evolution / 纵向分析')
    
    pdf.sh('2.1 Phase 1: Offline Dominance (2015-2019)')
    pdf.p('2015-2019年，英国宠物市场由线下渠道主导。Pets at Home以500+门店网络占据22-24%市场份额，Amazon宠物品类处于起步期（2016年季度销售额约GBP 30M，年增40%但绝对规模有限）。电商占比不足15%。关键事件：Lily\'s Kitchen 2015年获Catterton PE投资，标志着资本开始关注天然宠物食品赛道。')
    
    pdf.sh('2.2 Phase 2: Pandemic Catalyst (2020-2022)')
    pdf.p('2020-2021是分水岭。英国新增320万"疫情宠物"，宠物总数达3400万，63%家庭养宠。电商占比跃升至30%+。宠物食品营收增长60%+ YoY，销量增长30-40%。关键事件：Nestle Purina收购Lily\'s Kitchen（2020），大集团加速整合独立品牌。Fetch被Paws Holdings收购。Amazon UK宠物品类Bestseller格局2022年基本定型。')
    
    pdf.sh('2.3 Phase 3: Fragmentation & Consolidation (2023-Present)')
    pdf.p('当前英国宠物市场约GBP 12B（2024年）。Pets at Home仍为最大零售商（24%市场，FY25收入GBP 1.48B，820万VIP会员）。Amazon全球宠物品类$22.6B（2025），同比增长25.3%。核心驱动力：宠物"家庭成员化"趋势不可逆（预算抗周期性强）；千禧世代/Gen Z主导在线消费（24%宠物主将Amazon作为最常购买渠道）；英国2024Q1宠物消费量增3.2%（反观整体消费品放缓）；智能用品搜索量增465%+。')
    
    pdf.sh('2.4 UK Pet Owner Consumer Profile')
    pdf.table(['Metric', 'Data', 'Source'], [
        ['Pet Households', '63% (all-time high, 2024)', 'PDSA/Statista'],
        ['Total Pets', '36M (10.6M dogs / 10.8M cats)', 'PDSA PAW Report 2024'],
        ['Monthly Pet Spend', 'GBP 50-120/mo (food + supplies)', 'Grand View Research'],
        ['Online Purchase Share', '~38% online / 62% offline', 'Industry composite estimate'],
        ['Brand Loyalty Level', 'Medium-low (high for food, low for supplies)', 'Industry observation'],
        ['Price Sensitivity', 'Medium (value-sensitive, not purely price-driven)', 'Jungle Scout 2024 survey'],
        ['Decision Driver', 'Reviews > Brand Recognition > Price > Packaging', 'Amazon behavior analysis'],
    ], [46, 74, 50])
    
    pdf.box('Critical Consumer Insight',
        '英国宠物主人是价值敏感型而非价格敏感型。他们愿意为"对宠物好"的产品支付20-40%溢价，但会通过评论和社交媒体交叉验证。这意味着：产品质量 + 评论数量 + 品牌故事 = 转化率。24%的宠物主人每周至少购买一次宠物产品。')
    
    pdf.add_page()
    pdf.sh('2.5 Category Heat Map & Seasonality')
    pdf.table(['Category', 'GMV Share', 'Growth Trend', 'Margin Est.'], [
        ['Pet Food & Treats', '~65%', 'Stable (+5-8% YoY)', '15-25%'],
        ['Cat Litter & Cleaning', '~12%', 'Growing (+8-12% YoY)', '20-30%'],
        ['Health Supplements', '~8%', 'High growth (+15-25% YoY)', '45-65%'],
        ['Toys & Accessories', '~7%', 'Growing (+10-15% YoY)', '35-55%'],
        ['Grooming Products', '~5%', 'Growing (+8-12% YoY)', '30-45%'],
        ['Smart Pet Tech', '~3%', 'Explosive (+40-60% YoY)', '40-60%'],
    ], [42, 38, 52, 38])
    
    pdf.sh('Seasonality Patterns')
    pdf.p('Q4（10-12月）：贡献全年27%宠物品类收入，黑五+圣诞驱动。Q1（1-3月）：新宠领养高峰，用品采购旺季。夏季（6-8月）：出行用品、冷却垫、驱虫产品需求激增。Amazon Pet Day（5月）：年增长6.3%（2024年数据）。建议：新品上市最佳窗口为Q1（配合领养潮）或Q3初（为Q4蓄力）。')
    
    # ==== CH3: HORIZONTAL ANALYSIS ====
    pdf.add_page()
    pdf.ch('3. Horizontal Analysis: Amazon UK Competition / 横向分析')
    
    pdf.sh('3.1 Top 20 Competitor Landscape')
    pdf.p('以下基于Grips Intelligence、Jungle Scout、Similarweb等第三方工具综合整理（2024-2026年公开数据）。注意：Amazon不公开实时BSR排名与销量，此处为行业推估，仅供参考。')
    
    pdf.table(['Rk', 'Brand', 'Parent', 'Positioning', 'Key Category', 'Price Band'], [
        ['1', 'Purina/PRO PLAN', 'Nestle', 'Premium/Vet-rec', 'Dog/Cat Food', 'GBP 15-55'],
        ['2', 'Pedigree/Whiskas', 'Mars', 'Mass/Value', 'Dog/Cat Food', 'GBP 5-30'],
        ['3', 'Royal Canin', 'Mars', 'Premium/Breed', 'Prescription Food', 'GBP 20-80'],
        ['4', 'Catsan', 'Mars', 'Mid/Litter Expert', 'Cat Litter', 'GBP 8-20'],
        ['5', 'Sheba', 'Mars', 'Premium/Cat', 'Wet Cat Food', 'GBP 4-25'],
        ['6', 'Harringtons', 'Independent', 'Mid/Natural', 'Dog/Cat Food', 'GBP 8-35'],
        ['7', "Lily's Kitchen", 'Nestle Purina', 'Premium/Organic', 'Dog/Cat Food', 'GBP 10-50'],
        ['8', 'Kong', 'Independent(US)', 'Premium/Durable', 'Chew Toys', 'GBP 5-25'],
        ['9', 'Wagg', 'Independent(UK)', 'Economy', 'Dog Food/Treats', 'GBP 3-15'],
        ['10', "Butcher's", 'Independent(UK)', 'Mid/Natural Meat', 'Wet Dog Food', 'GBP 6-25'],
        ['11-15', 'Beco, Green&Wilds', 'Independent/DTC', 'Eco/Sustainable', 'Toys/Bowls/Access', 'GBP 5-35'],
        ['16-20', 'Amazon Basics', 'Amazon PL', 'Ultra-Value', 'Pee Pads/Basics', 'GBP 3-15'],
    ], [8, 33, 28, 30, 38, 33])
    
    pdf.add_page()
    pdf.sh('3.2 Competitive Depth Analysis')
    
    pdf.sb('Red Ocean / 红海区')
    pdf.b('宠物食品（干/湿粮）-- 竞争烈度: Extreme')
    pdf.p('Mars与Nestle合计占据~70-80%货架份额。头部产品评论10000+（评论壁垒极高），新品牌冷启动极其困难。护城河由品牌认知 + 兽医推荐 + 亚马逊算法加权 + 规模供应链四层构成。结论：除非拥有百年品牌资产，否则不推荐正面交锋。')
    
    pdf.b('猫砂品类 -- 竞争烈度: High')
    pdf.p('Catsan高端 + AmazonBasics低端两极格局，中间地带反而有空间。核心壁垒是物流成本（大体积+高重量），FBA费用吃掉大部分利润。轻量化/压缩型产品可作为差异化入口。')
    
    pdf.sb('Blue Ocean / 蓝海区')
    pdf.b('宠物保健品/补充剂 -- 竞争烈度: Medium-Low | 推荐指数: 5/5')
    pdf.p('搜索量增长远超平均（益生菌+85%、关节+60%、CBD趋势+120%）。头部品牌集中度低（无单品牌超15%份额），Amazon上尚无绝对领导品牌。壁垒在合规（VMD审批）+内容教育，但这也正是护城河所在。毛利率45-65%。')
    
    pdf.b('智能宠物用品 -- 竞争烈度: Medium | 推荐指数: 4/5')
    pdf.p('自动喂食器搜索+465%，宠物DNA检测+325%。PETKIT等品牌靠技术创新快速切入。中国供应链天然优势。PPC竞争正在升温但远未饱和。毛利率40-60%。')
    
    pdf.b('环保/可持续宠物玩具和配件 -- 竞争烈度: Medium | 推荐指数: 5/5')
    pdf.p('Beco Pets、Green & Wilds等品牌年增30-50%。消费者愿为环保支付20-40%溢价。ASIN级竞争中等，品牌层竞争加速但尚未固化。毛利率35-55%。')
    
    pdf.sb('Weak Competition / 弱竞争区（机会型）')
    pdf.p('爬虫/小宠/鸟类用品：总量小但竞争极低，适合品牌矩阵补充。宠物旅行/出行用品：季节性但利润率高。宠物功能性服饰：尺码退换货是痛点，需精细化运营能力。')
    
    pdf.sh('3.3 Brand Moat Assessment')
    pdf.table(['Moat Type', 'Example', 'Strength', 'Breachability'], [
        ['Brand Search Dominance', 'Purina/Pedigree', '5/5 locks', 'Near impossible head-on'],
        ['Veterinary Channel Lock-in', 'Royal Canin/Hills', '4/5 locks', 'Years of investment'],
        ['Review Volume (10K+)', 'Kong', '4/5 locks', 'Time + operations (~18mo)'],
        ['Supply Chain Scale', 'Mars/Nestle', '5/5 locks', 'Cannot compete directly'],
        ['A+ Content / Brand Store', "Lily's Kitchen", '3/5 locks', '~6 months to catch up'],
        ['Pricing Power (Premium)', 'Beco/Green&Wilds', '2/5 locks', 'New brands can enter'],
    ], [47, 38, 38, 47])
    
    pdf.box('Core Insight',
        '用品赛道壁垒远低于食品。食品赛道头部品牌几乎不可撼动。在用品/保健品赛道，产品质量 + Listing内容 + PPC策略可以在12-18个月内建立有效竞争地位。这是品牌工厂最有价值的战略窗口。')
    
    pdf.add_page()
    pdf.sh('3.4 New Brand Entry Case Studies')
    
    pdf.sb('Case 1: Lily\'s Kitchen -- Most Classic UK Brand Rise')
    pdf.p('路径：2008年厨房创业 → 2015 Catterton PE投资 → 2019进入Amazon UK（快速布局A+ Content和Brand Store）→ 2020 Nestle Purina收购（保留独立运营）→ 2021 B Corp第三次认证 → 英国杂货渠道销售增27%+。启示：DTC品牌→Amazon→被巨头收购，是可复制的路径。关键要素：品牌故事真实性 + 高端定位 + 渠道多元化 + 被收购后保留品牌调性。')
    
    pdf.sb('Case 2: PETKIT -- Chinese Brand Going Global')
    pdf.p('路径：中国智能宠物品牌→定位"Smart Pet Tech"→避开食品红海→Amazon全球化。Amazon UK多个子品类Best Seller，4.3+星评论。关键要素：技术创新（差异化）+ AI驱动PPC + 优秀A+ Content。对中国品牌工厂的启示：智能用品赛道是中国供应链的最大优势区。')
    
    pdf.sb('Case 3: Beco Pets -- UK Eco Brand via Amazon')
    pdf.p('路径：2012年创立→"竹子纤维碗+天然橡胶玩具"→Eco-friendly关键词缝隙切入Amazon UK→Pets at Home + Amazon + 独立站三线并行。关键要素：B Corp认证 + 碳中和承诺 + 透明供应链。启示：环保定位在UK市场是有效的品牌溢价杠杆。')
    
    pdf.sb('Case 4: Express Pet Supplies -- Brand Protection Model')
    pdf.p('策略：利用Amazon Transparency防伪+客户互动功能→正品认证建立信任→Amazon官方收录为品牌保护标杆案例。启示：品牌保护本身就是差异化武器，尤其对拥有垄断权的品牌而言。')
    
    pdf.sh('3.5 Failure Analysis: Why 73% Fail Within 2 Years')
    pdf.p('根据Emplicit 2025年报告，73%的宠物品牌在Amazon上两年内失败。五大死因：')
    pdf.b('1. Listing未优化')
    pdf.p('标题/五点/后台关键词冗余或缺失→算法不给流量→恶性循环。2026年的Amazon算法需要"语义丰富度"而非关键词堆砌。')
    pdf.b('2. PPC管理不善')
    pdf.p('不设负关键词→浪费15-30%预算在无关点击。CPC预计2025年上涨15-30%。竞品品牌检索流失率高达30%（30%搜索你品牌的用户最终买了竞品）。')
    pdf.b('3. 库存管理失误')
    pdf.p('断货是排名杀器。Amazon算法对缺货惩罚极其严厉，一次断货可能让BSR掉出前100。AI预测+安全库存是底线。')
    pdf.b('4. 未差异化')
    pdf.p('跟卖/低价策略在宠物品类不可持续（无法与Amazon Basics竞争）。必须找到独特价值主张。Premium定位必须配Premium级别内容。')
    pdf.b('5. 内容贫乏')
    pdf.p('无A+ Content / Brand Store / Video → 转化率远低于品类均值。Q4占全年27%收入，内容质量直接影响旺季收割能力。')
    
    # ==== CH4: CROSS ANALYSIS ====
    pdf.add_page()
    pdf.ch('4. Cross Analysis: Strategic Recommendations / 交叉洞察')
    
    pdf.sh('4.1 Blue Ocean x Time Window Matrix')
    pdf.table(['Sub-category', 'Competition', 'Growth', 'Window', 'Leverage', 'Score'], [
        ['Pet Supplements', 'Low-Med', 'High', 'Now-2027', 'Med-High', '5/5'],
        ['Eco Toys/Accessories', 'Med', 'Growing', 'Now-2027', 'High', '5/5'],
        ['Smart Pet Products', 'Med', 'High', 'Now-2028', 'Med', '4/5'],
        ['Pet Care (Grooming)', 'Low-Med', 'Growing', 'Now-2026', 'High', '4/5'],
        ['Pet Pads/Cleaning', 'Med-High', 'Growing', 'Urgent', 'Med', '3/5'],
        ['Pet Food (Dry/Wet)', 'Extreme', 'Stable', 'Closed', 'Low', '2/5'],
    ], [38, 28, 28, 28, 24, 24])
    pdf.p('注：Leverage = 区域垄断权在该品类的可转化价值。Score = 综合推荐指数。')
    
    pdf.sh('4.2 Strategic Pathway')
    
    pdf.sb('Priority 1: Brand-first Entry into Supplies + Supplements')
    pdf.p('路径：先用品（玩具/配件/护理品）→ 再保健品 → 最后考虑食品。Amazon UK为主战场（占英国宠物电商流量~40-50%）。同时布局独立站DTC + Pets at Home渠道积累品牌势能。利用垄断权建立品牌背书："[Brand Name] -- UK Official Authorized Distributor"。')
    
    pdf.sb('Priority 2: Focus on 3 Sub-categories')
    pdf.table(['Sub-category', 'Difficulty', 'Margin', '18-Mo GMV Potential'], [
        ['Pet Nutrition Supplements', 'Med-High (compliance)', '45-65%', 'GBP 500K - 1.5M'],
        ['Eco Toys + Accessories', 'Low (standard goods)', '35-55%', 'GBP 300K - 800K'],
        ['Smart Pet Products', 'Med-High (tech/R&D)', '40-60%', 'GBP 200K - 600K'],
    ], [52, 48, 30, 40])
    
    pdf.sb('Key Tactical Playbook')
    pdf.b('1. Listing Investment: No Upper Limit')
    pdf.p('A+ Content Premium（品牌故事+对比图表+生活方式图）。Brand Store至少3个子页面（品牌故事/产品系列/教育内容）。视频内容覆盖产品使用+开箱+对比测评。前3个月PPC预算占GMV 25-35%（进攻期ACoS容忍度高）。Sponsored Products 80-85% / Sponsored Brands 13% / Sponsored Display 2-3% 的预算分配模型。')
    
    pdf.b('2. Review Cold Start Strategy')
    pdf.p('Amazon Vine计划（合法种子评论，30个评论起步）。品牌官网+Mailing List邀请购买者留评（不诱导，合规操作）。初期目标：100个4.3星+评论（12周内达成）。提醒：UK消费者比US消费者更看重评论真实性，虚假评论风险极高。')
    
    pdf.b('3. Channel Control via Monopoly Rights')
    pdf.p('授权经销商制度从Day 1开始执行。Amazon Brand Registry + Transparency防伪双保险。MAP（最低广告价格）政策强制执行——这是垄断权最直接的价值转化。未经授权的第三方卖家发现后立即投诉下架。')
    
    pdf.b('4. Content Marketing Differentiation')
    pdf.p('英国消费者对"Made in Britain"有溢价意愿。若产品有UK仓储/本地化包装，作为核心卖点。品牌故事融入"区域垄断权"建立的信任背书——"The Only Official Authorized Distributor in the UK"。')
    
    pdf.add_page()
    pdf.sh('4.3 Multi-Platform Strategy')
    pdf.table(['Platform', 'Role', 'Strategy Focus', 'Priority'], [
        ['Amazon UK', 'Traffic acquisition + Scale', 'Ultimate listing + PPC + reviews', '5/5'],
        ['DTC (Shopify)', 'Brand experience + Max profit', 'Content + Email + Private traffic', '4/5'],
        ['Pets at Home Online', 'Brand trust badge', 'Leverage 8.2M member base', '3/5'],
        ['Fetch (Paws Group)', 'Incremental reach', 'Tap Tesco ecosystem partnership', '2/5'],
    ], [38, 46, 56, 30])
    
    pdf.p('关键趋势：Fetch被Paws Holdings收购后整合Pet-Supermarket.co.uk + PetMeds，形成DTC+药品融合平台。Pets at Home正从"零售商"转型为"宠物生态系统"（零售+兽医+美容+保险）。英国在线宠物零售行业增长率仅0.8%（IBISWorld）——这是增量竞争，需要主动创造需求而非被动承接流量。')
    
    pdf.sh('4.4 Regulatory & Compliance')
    
    pdf.sb('Import Tariffs & VAT')
    pdf.table(['Item', 'Details'], [
        ['Import Duty', '5-12% depending on HS Code classification (higher for processed pet food)'],
        ['Standard VAT', '20% (2026); goods under GBP 135: platform collects VAT'],
        ['EORI Number', 'GB EORI required for all commercial imports'],
        ['Origin Certificate', 'Form A or general COO required for Chinese-origin goods'],
        ['New 2025 Rules', 'Safety & Security Declarations mandatory for EU imports from Jan 31, 2025'],
        ['UK-EU Trade Deal', 'Signed May 2025 - removes EHC for animal products (EU-UK route only)'],
    ], [42, 128])
    
    pdf.sb('Pet Food & Supplement Approval Pathways')
    pdf.b('Pet Food (with animal-origin ingredients):')
    pdf.p('Import via BTOM (Border Target Operating Model) risk assessment. Pre-notification via IPAFFS system. May require Export Health Certificate (EHC). High-risk categories subject to physical border inspection. Estimated approval timeline: 2-6 months for first import.')
    
    pdf.b('Pet Supplements:')
    pdf.p('Classification depends on ingredients and claims: Vitamins/minerals/probiotics without therapeutic claims = regulated as pet food (UK Pet Food member standards). Products claiming to treat/prevent disease = regulated under Veterinary Medicines Regulations 2024 (VMD approval required). VMR 2024 (effective May 17, 2024) reduced some approval burdens. Supplement approval timeline: 6-12 months (if classified as vet medicine); 1-3 months (if food supplement).')
    
    pdf.b('Pet Supplies (non-food/non-drug):')
    pdf.p('Standard consumer goods - no special approval needed. UKCA/CE marking required. Eco claims must be substantiated (UK Green Claims Code enforcement active). Children-style pet toys may need additional safety testing under toy safety regulations.')
    
    pdf.sb('Compliance Cost Estimate')
    pdf.table(['Compliance Item', 'One-Time Cost', 'Annual Maintenance'], [
        ['EORI Registration', 'GBP 0 (free)', 'GBP 0'],
        ['UK Authorized Representative', 'GBP 500 - 1,500', 'GBP 300 - 800'],
        ['Pet Food Safety Testing', 'GBP 2,000 - 5,000 per SKU', 'GBP 500 - 1,000/SKU'],
        ['Supplement VMD Approval', 'GBP 5,000 - 15,000', 'GBP 2,000 - 5,000'],
        ['UKCA/CE Testing', 'GBP 1,000 - 3,000 per SKU', 'GBP 500/SKU'],
        ['VAT Registration + Filing', 'GBP 200 - 500', 'GBP 800 - 2,000/year'],
        ['TOTAL (Non-Food Supplies)', 'GBP 2,000 - 6,000', 'GBP 1,500 - 3,500/year'],
        ['TOTAL (Food/Supplement)', 'GBP 8,000 - 25,000', 'GBP 4,000 - 8,000/year'],
    ], [52, 55, 63])
    
    pdf.add_page()
    pdf.sh('4.5 Risk Assessment')
    pdf.table(['Risk', 'Probability', 'Impact', 'Mitigation Strategy'], [
        ['Amazon Suspension', 'Medium', 'Critical', 'Strict compliance, multi-platform, DTC fallback'],
        ['Authorization Challenge', 'Low (monopoly)', 'High', 'Legal contracts + Brand Registry + Transparency'],
        ['GBP FX Volatility', 'High', 'Medium', 'UK warehousing + dynamic pricing + hedging'],
        ['UK Recession', 'Medium', 'Medium', 'Pet spend historically recession-resistant'],
        ['Compliance Failure', 'Low', 'High', 'Pre-approve all, 6-month prep buffer, UK agent'],
        ['Supply Chain Disruption', 'Medium', 'High', 'UK 3PL warehouse + Amazon FBA dual-track'],
        ['PPC Cost Inflation', 'High', 'Medium', 'AI bid optimization, negative keyword audit weekly'],
    ], [42, 24, 22, 82])
    
    pdf.box('Final Strategic Verdict',
        '英国宠物用品跨境电商市场正处于黄金窗口期。用品+保健品赛道结构碎片化、增长强劲、垄断权可有效转化。'
        '建议以"品牌化Amazon UK旗舰店 + DTC独立站 + 授权分销"三引擎驱动，在12-18个月内建立品类认知。'
        'Q1/Q3新品上市，Q4收割。合规先行（提前6个月），内容为王（不设预算上限）。核心风险可控，回报可观。')
    
    # ==== CH5: APPENDIX ====
    pdf.add_page()
    pdf.ch('5. Appendix / 附录')
    pdf.sh('5.1 Data Sources')
    pdf.table(['Source', 'Type', 'Confidence'], [
        ['PDSA PAW Report 2024', 'Primary data', '5/5'],
        ['Statista / ONS', 'Primary data', '5/5'],
        ['Grand View Research', 'Industry report', '4/5'],
        ['Mordor Intelligence', 'Industry report', '4/5'],
        ['Grips Intelligence', 'Market intelligence', '4/5'],
        ['Emplicit (Amazon Pet Brands 2025)', 'Industry analysis', '4/5'],
        ['Jungle Scout Consumer Survey', 'Market research', '3/5'],
        ['IBISWorld (UK Online Pet Retail)', 'Industry analysis', '4/5'],
        ['Pet Gazette (Top 30 UK Retailers)', 'Industry ranking', '4/5'],
        ['GOV.UK (DEFRA / APHA / VMD)', 'Official regulation', '5/5'],
        ['UK Pet Food (formerly PFMA)', 'Industry association', '5/5'],
        ['Similarweb / AMZScout', 'Market intelligence tools', '3/5'],
    ], [70, 52, 48])
    
    pdf.sh('5.2 Data Limitations')
    pdf.p('Amazon UK实时BSR排名和销量的"月销量估算"为行业推断（Amazon不公开此数据），基于第三方工具推算，存在误差。部分品牌的具体GMV为商业机密，此处使用行业推断。英国消费者数据基于公开报告和调研，可能存在抽样偏差。标有"暂缺"的字段表示无法从公开渠道获取可靠数据。')
    
    pdf.sh('5.3 Disclaimer')
    pdf.p('本报告基于截至2026年6月的公开信息和行业分析判断，仅供战略决策参考。不构成法律、税务、投资或商业建议。实际市场准入前，必须咨询专业英国律师、会计师和合规顾问。市场有风险，进入需谨慎。')
    
    # ---- FINAL ----
    pdf.ln(12)
    pdf.set_font('SimHei', '', 15)
    pdf.set_text_color(*pdf.COLOR_DARK)
    pdf.cell(0, 10, '--- End of Report / 报告完 ---', align='C')
    pdf.ln(8)
    pdf.set_font('Arial', '', 9)
    pdf.set_text_color(160, 160, 160)
    pdf.cell(0, 8, '(c) 2026 LouieKeung. All Rights Reserved.', align='C')
    
    # Save
    out = r'C:\Users\73991\.openclaw\workspace\khazix\reports\uk_pet_supplies_hv_analysis.pdf'
    pdf.output(out)
    print(f'PDF report generated: {out}')
    print(f'Total pages: {pdf.page_no()}')

if __name__ == '__main__':
    build()
