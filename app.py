import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta

# ==================== Apple Design System ====================
st.set_page_config(
    page_title="FundMaster - 专业基金投资管理平台",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apple Design System 配色
APPLE_BG = "#F5F5F7"
APPLE_CARD_BG = "#FFFFFF"
APPLE_BLUE = "#0071E3"
APPLE_BLUE_HOVER = "#0077ED"
APPLE_TEXT = "#1D1D1F"
APPLE_TEXT_SECONDARY = "#86868B"
APPLE_GREEN = "#34C759"
APPLE_RED = "#FF3B30"
APPLE_GOLD = "#D4A853"
APPLE_BORDER = "#E5E5EA"

# 全局CSS样式
st.markdown(f"""
<style>
    /* 全局背景 */
    .stApp {{
        background-color: {APPLE_BG};
    }}
    
    /* 卡片样式 */
    .card {{
        background: {APPLE_CARD_BG};
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        margin-bottom: 16px;
    }}
    
    /* 标题样式 */
    h1, h2, h3 {{
        color: {APPLE_TEXT} !important;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif;
    }}
    
    /* 主要文字 */
    .stMarkdown, .stText {{
        color: {APPLE_TEXT};
    }}
    
    /* 次要文字 */
    .secondary-text {{
        color: {APPLE_TEXT_SECONDARY};
        font-size: 14px;
    }}
    
    /* 指标卡片 */
    .metric-card {{
        background: {APPLE_CARD_BG};
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }}
    
    .metric-value {{
        font-size: 28px;
        font-weight: 600;
        color: {APPLE_TEXT};
    }}
    
    .metric-label {{
        font-size: 13px;
        color: {APPLE_TEXT_SECONDARY};
        margin-top: 4px;
    }}
    
    /* 正收益 */
    .positive {{
        color: {APPLE_GREEN};
    }}
    
    /* 负收益 */
    .negative {{
        color: {APPLE_RED};
    }}
    
    /* 侧边栏 */
    section[data-testid="stSidebar"] {{
        background: {APPLE_CARD_BG};
        border-right: 1px solid {APPLE_BORDER};
    }}
    
    /* 按钮样式 */
    .stButton > button {{
        background: {APPLE_BLUE};
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 20px;
        font-weight: 500;
    }}
    
    .stButton > button:hover {{
        background: {APPLE_BLUE_HOVER};
    }}
    
    /* 自定义指标显示 */
    div[data-testid="stMetricValue"] {{
        color: {APPLE_TEXT};
        font-weight: 600;
    }}
    
    div[data-testid="stMetricLabel"] {{
        color: {APPLE_TEXT_SECONDARY};
    }}
</style>
""", unsafe_allow_html=True)

# ==================== 模拟数据 ====================
@st.cache_data
def get_portfolio_data():
    """获取投资组合数据"""
    return pd.DataFrame({
        '基金代码': ['161039', '161725', '110011', '000001', '001552'],
        '基金名称': ['富国天惠成长混合', '招商中证白酒指数', '易方达中小盘混合', '平安策略先锋混合', '广发纯债债券'],
        '持仓金额': [125000, 98000, 85000, 72000, 55000],
        '持仓占比': [['31.25%', '24.50%', '21.25%', '18.00%', '13.75%']][0],
        '最新净值': [2.4567, 1.8234, 3.5678, 2.1234, 1.1234],
        '持有收益': [12500, -3200, 8900, 4500, 2100]
    })

@st.cache_data
def get_returns_data():
    """获取收益数据"""
    dates = pd.date_range(end=datetime.now(), periods=90, freq='D')
    np.random.seed(42)
    returns = np.cumsum(np.random.randn(90) * 0.02)
    portfolio_value = 400000 * (1 + returns)
    return pd.DataFrame({
        '日期': dates,
        '组合净值': portfolio_value
    })

@st.cache_data
def get_fund_list():
    """获取基金列表"""
    funds = [
        {'代码': '161039', '名称': '富国天惠成长混合', '类型': '混合型', '基金经理': '朱少醒', '规模': '320亿', '近一年': '+18.56%'},
        {'代码': '161725', '名称': '招商中证白酒指数', '类型': '股票指数', '基金经理': '侯昊', '规模': '680亿', '近一年': '+12.34%'},
        {'代码': '110011', '名称': '易方达中小盘混合', '类型': '混合型', '基金经理': '张坤', '规模': '890亿', '近一年': '+15.67%'},
        {'代码': '000001', '名称': '平安策略先锋混合', '类型': '混合型', '基金经理': '李化松', '规模': '156亿', '近一年': '+22.45%'},
        {'代码': '001552', '名称': '广发纯债债券', '类型': '债券型', '基金经理': '张雪', '规模': '420亿', '近一年': '+4.56%'},
        {'代码': '161706', '名称': '景顺长城新兴成长', '类型': '混合型', '基金经理': '刘彦春', '规模': '520亿', '近一年': '+19.23%'},
    ]
    return pd.DataFrame(funds)

# ==================== 侧边栏导航 ====================
def render_sidebar():
    """渲染侧边栏导航"""
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px 0;">
            <h2 style="color: {APPLE_BLUE} !important; margin: 0;">📊 FundMaster</h2>
            <p class="secondary-text" style="margin-top: 8px;">专业基金投资管理</p>
        </div>
        """, unsafe_allow_html=True)
        
        menu_options = [
            ("📊 总览仪表盘", "dashboard"),
            ("💼 我的持仓", "portfolio"),
            ("📈 收益分析", "returns_analysis"),
            ("🔍 基金搜索", "fund_search"),
            ("🏆 经理排名", "manager_ranking"),
            ("💰 交易操作", "trading"),
            ("⚙️ 账户设置", "settings")
        ]
        
        menu_labels = [option[0] for option in menu_options]
        menu_values = [option[1] for option in menu_options]
        
        selected = st.selectbox(
            "导航菜单",
            menu_labels,
            index=0,
            key="nav_select"
        )
        
        selected_page = menu_values[menu_labels.index(selected)]
        
        st.markdown("---")
        
        # 用户信息卡片
        st.markdown(f"""
        <div class="card" style="padding: 16px;">
            <div style="display: flex; align-items: center; gap: 12px;">
                <div style="width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(135deg, {APPLE_BLUE}, {APPLE_GOLD}); display: flex; align-items: center; justify-content: center; color: white; font-weight: 600;">
                    投
                </div>
                <div>
                    <div style="font-weight: 600; color: {APPLE_TEXT};">投资者</div>
                    <div class="secondary-text">专业版</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        return selected_page

# ==================== 页面内容 ====================
def render_dashboard():
    """总览仪表盘页面"""
    st.markdown("# 📊 总览仪表盘")
    st.markdown("---")
    
    # 获取数据
    portfolio_df = get_portfolio_data()
    returns_df = get_returns_data()
    
    # 顶部指标卡片
    col1, col2, col3, col4 = st.columns(4)
    
    total_investment = portfolio_df['持仓金额'].sum()
    total_earnings = portfolio_df['持有收益'].sum()
    total_return = (total_earnings / (total_investment - total_earnings)) * 100
    
    with col1:
        st.metric("总资产", f"¥{total_investment:,.0f}", delta=f"¥{total_earnings:+,.0f}")
    with col2:
        st.metric("持仓收益", f"¥{total_earnings:+,.0f}", delta=f"{total_return:+.2f}%")
    with col3:
        st.metric("持仓基金数", f"{len(portfolio_df)}", delta="较昨日 +0")
    with col4:
        st.metric("组合年化", f"{total_return*1.2:.2f}%", delta="稳健")
    
    st.markdown("### 📈 组合走势")
    
    # 绘制组合净值走势图
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=returns_df['日期'],
        y=returns_df['组合净值'],
        mode='lines',
        fill='tozeroy',
        line=dict(color=APPLE_BLUE, width=2),
        fillcolor=f'rgba(0, 113, 227, 0.1)'
    ))
    
    fig.update_layout(
        paper_bgcolor='white',
        plot_bgcolor='white',
height=400,
        margin=dict(l=40, r=40, t=20, b=40),
        xaxis=dict(
            showgrid=True,
            gridcolor=APPLE_BORDER,
            tickformat='%m-%d'
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor=APPLE_BORDER,
            tickformat='¥{:.0f}'
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # 持仓分布
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🥧 持仓分布")
        labels = portfolio_df['基金名称'].tolist()
        values = portfolio_df['持仓金额'].tolist()
        
        fig_pie = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.5,
            marker=dict(colors=['#0071E3', '#34C759', '#FF9500', '#FF3B30', '#5856D6'])
        )])
        
        fig_pie.update_layout(
            paper_bgcolor='white',
            height=350,
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2)
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.markdown("### 🏆 持仓明细")
        
        # 简化表格显示
        display_df = portfolio_df[['基金代码', '基金名称', '持仓金额', '持有收益']].copy()
        display_df['持仓金额'] = display_df['持仓金额'].apply(lambda x: f"¥{x:,.0f}")
        display_df['持有收益'] = display_df['持有收益'].apply(lambda x: f"{'+' if x >= 0 else ''}{x:,.0f}")
        
        st.dataframe(
            display_df,
            hide_index=True,
            use_container_width=True,
            height=350
        )

def render_portfolio():
    """持仓分析页面"""
    st.markdown("# 💼 我的持仓")
    st.markdown("---")
    
    portfolio_df = get_portfolio_data()
    
    # 筛选和搜索
    col1, col2 = st.columns([3, 1])
    with col1:
        search = st.text_input("🔍 搜索基金", placeholder="输入基金代码或名称")
    with col2:
        sort_by = st.selectbox("排序方式", ["持仓金额", "持有收益", "基金代码"])
    
    if search:
        portfolio_df = portfolio_df[
            portfolio_df['基金代码'].str.contains(search) | 
            portfolio_df['基金名称'].str.contains(search)
        ]
    
    # 持仓表格
    st.markdown("### 持仓详情")
    
    for idx, row in portfolio_df.iterrows():
        return_pct = (row['持有收益'] / (row['持仓金额'] - row['持有收益'])) * 100
        return_color = APPLE_GREEN if row['持有收益'] >= 0 else APPLE_RED
        
        with st.expander(f"{row['基金代码']} - {row['基金名称']}", expanded=True):
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                st.markdown("**基金代码**")
                st.markdown(f"```{row['基金代码']}```")
            with col2:
                st.markdown("**基金名称**")
                st.markdown(f"_{row['基金名称']}_")
            with col3:
                st.markdown("**持仓金额**")
                st.markdown(f"¥{row['持仓金额']:,.0f}")
            with col4:
                st.markdown("**最新净值**")
                st.markdown(f"{row['最新净值']:.4f}")
            with col5:
                st.markdown("**持有收益**")
                st.markdown(f"<span style='color:{return_color}'>{row['持有收益']:+,.0f}</span> ({return_pct:+.2f}%)", unsafe_allow_html=True)

def render_returns_analysis():
    """收益分析页面"""
    st.markdown("# 📈 收益分析")
    st.markdown("---")
    
    returns_df = get_returns_data()
    portfolio_df = get_portfolio_data()
    
    # 时间区间选择
    col1, col2, col3 = st.columns(3)
    with col1:
        period = st.selectbox("时间区间", ["近一周", "近一月", "近三月", "近半年", "近一年", "今年以来", "成立以来"])
    with col2:
        compare = st.checkbox("对比沪深300", value=True)
    with col3:
        benchmark = st.selectbox("基准对比", ["沪深300", "中证500", "创业板指", "同类平均"])
    
    # 收益指标
    total_investment = portfolio_df['持仓金额'].sum()
    total_earnings = portfolio_df['持有收益'].sum()
    total_return = (total_earnings / (total_investment - total_earnings)) * 100
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("累计收益", f"¥{total_earnings:+,.0f}", delta=f"{total_return:+.2f}%")
    with col2:
        st.metric("年化收益", f"{total_return*1.2:.2f}%", delta="超越基准")
    with col3:
        st.metric("最大回撤", "-8.56%", delta="可控风险")
    with col4:
        st.metric("夏普比率", "1.85", delta="优秀")
    
    # 收益曲线对比图
    st.markdown("### 📊 收益走势对比")
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # 组合收益
    fig.add_trace(
        go.Scatter(
            x=returns_df['日期'],
            y=returns_df['组合净值'],
            name="组合净值",
            line=dict(color=APPLE_BLUE, width=2)
        ),
        secondary_y=False
    )
    
    # 模拟基准收益
    benchmark_returns = returns_df['组合净值'] * 0.95 + np.random.randn(len(returns_df)) * 1000
    fig.add_trace(
        go.Scatter(
            x=returns_df['日期'],
            y=benchmark_returns,
            name="沪深300",
            line=dict(color=APPLE_RED, width=2, dash='dash')
        ),
        secondary_y=False
    )
    
    fig.update_layout(
        paper_bgcolor='white',
        plot_bgcolor='white',
        height=450,
        margin=dict(l=40, r=40, t=20, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(showgrid=True, gridcolor=APPLE_BORDER),
        yaxis=dict(showgrid=True, gridcolor=APPLE_BORDER)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # 收益归因分析
    st.markdown("### 📋 收益归因分析")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 收益来源")
        attribution_data = pd.DataFrame({
            '来源': ['股票仓位收益', '行业配置收益', '基金选择收益', '债券收益', '其他收益'],
            '贡献': [8500, 3200, 2100, 450, -250]
        })
        
        fig_bar = go.Figure(go.Bar(
            x=attribution_data['来源'],
            y=attribution_data['贡献'],
            marker_color=[APPLE_BLUE if x >= 0 else APPLE_RED for x in attribution_data['贡献']]
        ))
        
        fig_bar.update_layout(
            paper_bgcolor='white',
            plot_bgcolor='white',
            height=300,
            margin=dict(l=40, r=20, t=20, b=40),
            yaxis=dict(showgrid=True, gridcolor=APPLE_BORDER)
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.markdown("#### 风险指标")
        
        risk_metrics = pd.DataFrame({
            '指标': ['波动率', '最大回撤', '夏普比率', '卡玛比率', '信息比率'],
            '数值': ['12.5%', '8.56%', '1.85', '2.15', '1.23'],
            '评级': ['中等', '良好', '优秀', '优秀', '良好']
        })
        
        st.dataframe(risk_metrics, hide_index=True, use_container_width=True)

def render_fund_search():
    """基金搜索页面"""
    st.markdown("# 🔍 基金搜索")
    st.markdown("---")
    
    funds_df = get_fund_list()
    
    # 筛选条件
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        fund_type = st.selectbox("基金类型", ["全部", "股票型", "混合型", "债券型", "指数型"])
    with col2:
        scale_filter = st.selectbox("基金规模", ["全部", "100亿以上", "50-100亿", "50亿以下"])
    with col3:
        return_filter = st.selectbox("业绩筛选", ["全部", "近一年正收益", "近一年收益前50"])
    with col4:
        sort_by = st.selectbox("排序", ["近一年收益", "基金规模", "基金经理"])
    
    # 筛选数据
    if fund_type != "全部":
        type_map = {"股票型": "股票指数", "混合型": "混合型", "债券型": "债券型", "指数型": "股票指数"}
        funds_df = funds_df[funds_df['类型'] == type_map.get(fund_type, fund_type)]
    
    # 搜索框
    search = st.text_input("🔍 搜索基金代码、名称或基金经理", placeholder="输入关键词...")
    
    if search:
        funds_df = funds_df[
            funds_df['代码'].str.contains(search) | 
            funds_df['名称'].str.contains(search) |
            funds_df['基金经理'].str.contains(search)
        ]
    
    # 显示结果
    st.markdown(f"**找到 {len(funds_df)} 只基金**")
    
    for idx, row in funds_df.iterrows():
        return_val = float(row['近一年'].replace('%', '').replace('+', ''))
        return_color = APPLE_GREEN if return_val >= 0 else APPLE_RED
        
        with st.expander(f"{row['代码']} - {row['名称']}", expanded=False):
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                st.markdown("**基金类型**")
                st.markdown(f"_{row['类型']}_")
            with col2:
                st.markdown("**基金经理**")
                st.markdown(f"👤 {row['基金经理']}")
            with col3:
                st.markdown("**基金规模**")
                st.markdown(f"📊 {row['规模']}")
            with col4:
                st.markdown("**近一年收益**")
                st.markdown(f"<span style='color:{return_color}'>{row['近一年']}</span>", unsafe_allow_html=True)
            with col5:
                st.markdown("**操作**")
                if st.button(f"➕ 添加自选", key=f"add_{row['代码']}"):
                    st.success(f"已添加 {row['名称']} 到自选")

def render_manager_ranking():
    """经理排名页面"""
    st.markdown("# 🏆 经理排名")
    st.markdown("---")
    
    # 筛选条件
    col1, col2, col3 = st.columns(3)
    
    with col1:
        tenure = st.selectbox("任职年限", ["全部", "5年以上", "3-5年", "1-3年"])
    with col2:
        style = st.selectbox("投资风格", ["全部", "价值型", "成长型", "平衡型"])
    with col3:
        sort_by = st.selectbox("排序", ["管理规模", "年化收益", "获奖数量"])
    
    # 基金经理数据
    managers = pd.DataFrame({
        '排名': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        '基金经理': ['张坤', '朱少醒', '刘彦春', '侯昊', '周蔚文', '谢治宇', '董承非', '傅鹏博', '萧楠', '胡昕炜'],
        '管理基金': ['易方达蓝筹精选', '富国天惠成长', '景顺长城新兴成长', '招商中证白酒', '中欧新蓝筹', '兴全合润', '兴全趋势', '睿远成长价值', '易方达消费行业', '汇添富中盘价值'],
        '管理规模': ['890亿', '320亿', '520亿', '680亿', '450亿', '380亿', '290亿', '260亿', '310亿', '180亿'],
        '年化收益': ['18.5%', '16.2%', '19.8%', '15.6%', '14.2%', '17.8%', '13.5%', '16.9%', '17.2%', '14.8%'],
        '任职年限': ['12年', '18年', '8年', '6年', '15年', '9年', '11年', '5年', '10年', '7年'],
        '获奖数': ['15座', '12座', '10座', '8座', '11座', '9座', '7座', '6座', '8座', '5座']
    })
    
    st.markdown("### 顶级基金经理榜单")
    
    # 排名前三特别展示
    col1, col2, col3 = st.columns(3)
    
    top3 = managers.head(3)
    for i, (idx, row) in enumerate(top3.iterrows()):
        with [col1, col2, col3][i]:
            medal = ["🥇", "🥈", "🥉"][i]
            st.markdown(f"""
            <div class="card" style="text-align: center;">
                <div style="font-size: 40px;">{medal}</div>
                <h3 style="margin: 10px 0;">{row['基金经理']}</h3>
                <p class="secondary-text">{row['管理基金']}</p>
                <hr style="margin: 15px 0;">
                <div style="display: flex; justify-content: space-around;">
                    <div>
                        <div style="font-size: 12px; color: {APPLE_TEXT_SECONDARY};">管理规模</div>
                        <div style="font-weight: 600;">{row['管理规模']}</div>
                    </div>
                    <div>
                        <div style="font-size: 12px; color: {APPLE_TEXT_SECONDARY};">年化收益</div>
                        <div style="font-weight: 600; color: {APPLE_GREEN};">{row['年化收益']}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # 完整排名表格
    st.markdown("### 完整榜单")
    
    st.dataframe(
        managers,
        hide_index=True,
        use_container_width=True,
        height=400
    )

def render_trading():
    """交易操作页面"""
    st.markdown("# 💰 交易操作")
    st.markdown("---")
    
    # 账户余额
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 账户信息")
        
        st.markdown(f"""
        <div class="card">
            <div style="display: flex; justify-content: space-between; margin-bottom: 16px;">
                <span class="secondary-text">可用资金</span>
                <span style="font-size: 20px; font-weight: 600;">¥1,250,000</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 16px;">
                <span class="secondary-text">持仓市值</span>
                <span style="font-size: 20px; font-weight: 600;">¥445,000</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span class="secondary-text">总资产</span>
                <span style="font-size: 24px; font-weight: 700; color: {APPLE_BLUE};">¥1,695,000</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 今日交易")
        
        today_trades = pd.DataFrame({
            '时间': ['09:35:22', '10:15:48', '14:22:15'],
            '基金': ['富国天惠成长', '招商中证白酒', '易方达中小盘'],
            '操作': ['买入', '卖出', '买入'],
            '金额': ['¥10,000', '¥5,000', '¥8,000'],
            '状态': ['已成交', '已成交', '已成交']
        })
        
        st.dataframe(today_trades, hide_index=True, use_container_width=True)
    
    st.markdown("---")
    
    # 交易表单
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📝 交易下单")
        
        with st.form("trade_form"):
            col_a, col_b = st.columns(2)
            
            with col_a:
                trade_type = st.radio("交易类型", ["买入", "卖出"], horizontal=True)
            with col_b:
                fund_code = st.text_input("基金代码", placeholder="如: 161039")
            
            fund_name = st.text_input("基金名称", placeholder="自动填充", disabled=True)
            amount = st.number_input("交易金额(元)", min_value=100, value=1000, step=100)
            
            col_x, col_y = st.columns(2)
            
            with col_x:
                payment_method = st.selectbox("支付方式", ["银行卡", "余额宝", "活期理财"])
            with col_y:
                trade_password = st.text_input("交易密码", type="password")
            
            submit = st.form_submit_button("立即下单", type="primary", use_container_width=True)
            
            if submit:
                st.success(f"✅ {trade_type}指令已提交！\n\n基金: {fund_code}\n金额: ¥{amount:,.0f}")
    
    with col2:
        st.markdown("### ⚠️ 风险提示")
        
        st.info("""
        📌 投资有风险，入市需谨慎
        
        • 过往业绩不代表未来表现
        • 请仔细阅读基金招募说明书
        • 适当性匹配后再进行投资
        • 理性对待市场波动
        """)

def render_settings():
    """账户设置页面"""
    st.markdown("# ⚙️ 账户设置")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 👤 基本信息")
        
        with st.form("settings_form"):
            username = st.text_input("用户名", value="投资者")
            email = st.text_input("邮箱", value="investor@example.com")
            phone = st.text_input("手机号", value="138****8888")
            
            st.markdown("---")
            st.markdown("### 🔔 通知设置")
            
            email_notif = st.checkbox("邮件通知", value=True)
            sms_notif = st.checkbox("短信通知", value=False)
            push_notif = st.checkbox("推送通知", value=True)
            
            st.markdown("---")
            st.markdown("### 🛡️ 安全设置")
            
            old_pwd = st.text_input("原密码", type="password")
            new_pwd = st.text_input("新密码", type="password")
            confirm_pwd = st.text_input("确认新密码", type="password")
            
            save = st.form_submit_button("保存设置")
            
            if save:
                st.success("✅ 设置已保存")
    
    with col2:
        st.markdown("### 📊 数据统计")
        
        stats = pd.DataFrame({
            '项目': ['累计交易', '持有基金', '自选基金', '关注经理'],
            '数量': ['156笔', '5只', '12只', '8位']
        })
        
        st.dataframe(stats, hide_index=True, use_container_width=True)
        
        st.markdown("---")
        
        st.markdown("### 📋 操作日志")
        
        logs = pd.DataFrame({
            '时间': ['今天 14:30', '今天 10:15', '昨天 16:20'],
            '操作': ['查看收益', '买入基金', '修改设置']
        })
        
        st.dataframe(logs, hide_index=True, use_container_width=True)

# ==================== 主程序 ====================
def main():
    """主程序入口"""
    selected_page = render_sidebar()
    
    # 页面路由
    page_functions = {
        'dashboard': render_dashboard,
        'portfolio': render_portfolio,
        'returns_analysis': render_returns_analysis,
        'fund_search': render_fund_search,
        'manager_ranking': render_manager_ranking,
        'trading': render_trading,
        'settings': render_settings
    }
    
    if selected_page in page_functions:
        page_functions[selected_page]()

if __name__ == "__main__":
    main()
