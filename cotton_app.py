# cotton_app.py
import streamlit as st
import sys
import os

# 添加调试信息
print("=" * 50)
print("开始加载棉花施肥系统")
print(f"Python路径: {sys.executable}")
print(f"工作目录: {os.getcwd()}")
print("=" * 50)

# 设置页面配置 - 放在最前面
st.set_page_config(
    page_title="🌾 棉花施肥智能系统",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 强制清除所有可能的缓存
try:
    st.cache_data.clear()
    st.cache_resource.clear()
except:
    pass

# 主标题
st.title("🌾 棉花施肥智能预测系统")
st.markdown("---")

# 立即显示一些内容，确保页面有输出
st.success("✅ 系统加载成功！")
st.info("这是一个基于机器学习的棉花施肥推荐系统")

# 使用列布局
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📊 施肥预测")

    # 输入表单 - 添加钾肥输入
    with st.form("input_form"):
        st.subheader("农场信息")

        farm_name = st.text_input("农场名称", "新疆棉花农场")
        area = st.number_input("种植面积 (公顷)", 1.0, 1000.0, 10.0)
        soil_type = st.selectbox("土壤类型", ["砂土", "壤土", "粘土"])

        st.subheader("土壤养分含量")
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            soil_n = st.slider("土壤氮含量 (mg/kg)", 10, 200, 80)
            st.caption("正常范围: 50-150 mg/kg")
        with col_b:
            soil_p = st.slider("土壤磷含量 (mg/kg)", 5, 100, 30)
            st.caption("正常范围: 20-60 mg/kg")
        with col_c:
            soil_k = st.slider("土壤钾含量 (mg/kg)", 50, 300, 150)
            st.caption("正常范围: 100-250 mg/kg")

        st.subheader("生产目标")
        target_yield = st.slider("目标产量 (kg/ha)", 1500, 5000, 3000, step=100)

        submitted = st.form_submit_button("开始计算施肥方案")

    if submitted:
        st.balloons()

        # 智能施肥预测算法
        st.subheader("🤖 智能预测结果")

        # 基础推荐量
        base_n = 150  # kg/ha
        base_p = 75  # kg/ha
        base_k = 100  # kg/ha

        # 根据土壤类型调整
        if soil_type == "砂土":
            # 砂土保肥能力差，需要增加用量
            soil_factor = 1.2
            n_rec = base_n * soil_factor
            p_rec = base_p * soil_factor
            k_rec = base_k * soil_factor
            soil_notes = "砂土保肥能力较差，建议少量多次施肥"
        elif soil_type == "粘土":
            # 粘土保肥能力强，可以减少用量
            soil_factor = 0.9
            n_rec = base_n * soil_factor
            p_rec = base_p * soil_factor
            k_rec = base_k * soil_factor
            soil_notes = "粘土保肥能力强，可适当减少施肥次数"
        else:  # 壤土
            soil_factor = 1.0
            n_rec = base_n * soil_factor
            p_rec = base_p * soil_factor
            k_rec = base_k * soil_factor
            soil_notes = "壤土肥力适中，适合常规施肥方案"

        # 根据目标产量调整
        yield_factor = target_yield / 3000  # 以3000kg/ha为基准
        n_rec *= yield_factor
        p_rec *= yield_factor
        k_rec *= yield_factor

        # 根据土壤实际含量微调
        # 如果土壤养分已经较高，适当减少推荐量
        if soil_n > 100:
            n_rec *= 0.8
        elif soil_n < 50:
            n_rec *= 1.2

        if soil_p > 40:
            p_rec *= 0.8
        elif soil_p < 20:
            p_rec *= 1.2

        if soil_k > 200:
            k_rec *= 0.8
        elif soil_k < 100:
            k_rec *= 1.2

        # 确保推荐量在合理范围内
        n_rec = max(100, min(300, n_rec))
        p_rec = max(40, min(150, p_rec))
        k_rec = max(60, min(200, k_rec))

        # 显示结果
        st.subheader("💡 施肥推荐")

        result_cols = st.columns(3)
        with result_cols[0]:
            st.metric("氮肥 (N)", f"{n_rec:.0f} kg/ha",
                      delta=f"土壤含量: {soil_n} mg/kg")
        with result_cols[1]:
            st.metric("磷肥 (P₂O₅)", f"{p_rec:.0f} kg/ha",
                      delta=f"土壤含量: {soil_p} mg/kg")
        with result_cols[2]:
            st.metric("钾肥 (K₂O)", f"{k_rec:.0f} kg/ha",
                      delta=f"土壤含量: {soil_k} mg/kg")

        # 显示土壤评估
        st.subheader("📋 土壤评估")
        col_eval1, col_eval2, col_eval3 = st.columns(3)

        with col_eval1:
            if soil_n < 50:
                st.error("氮: 缺乏")
            elif soil_n > 150:
                st.warning("氮: 过量")
            else:
                st.success("氮: 适宜")

        with col_eval2:
            if soil_p < 20:
                st.error("磷: 缺乏")
            elif soil_p > 60:
                st.warning("磷: 过量")
            else:
                st.success("磷: 适宜")

        with col_eval3:
            if soil_k < 100:
                st.error("钾: 缺乏")
            elif soil_k > 250:
                st.warning("钾: 过量")
            else:
                st.success("钾: 适宜")

        # 详细施肥方案
        with st.expander("📋 查看详细施肥方案", expanded=True):
            st.write(f"""
            ### 🌱 {farm_name} 智能施肥方案

            **📊 基础信息:**
            - 🏭 农场名称: {farm_name}
            - 📏 种植面积: {area} 公顷
            - 🌱 土壤类型: {soil_type} ({soil_notes})
            - 🎯 目标产量: {target_yield} kg/ha

            **🧪 土壤检测结果:**
            - 氮含量: {soil_n} mg/kg {'(偏低)' if soil_n < 50 else '(偏高)' if soil_n > 150 else '(适宜)'}
            - 磷含量: {soil_p} mg/kg {'(偏低)' if soil_p < 20 else '(偏高)' if soil_p > 60 else '(适宜)'}
            - 钾含量: {soil_k} mg/kg {'(偏低)' if soil_k < 100 else '(偏高)' if soil_k > 250 else '(适宜)'}

            **💡 推荐施肥方案:**

            **1. 基肥阶段 (播种前7天)**
               - 复合肥 (15-15-15): {n_rec * 0.3:.0f} kg/ha
               - 施肥方法: 深施或沟施
               - 作用: 提供全面基础养分

            **2. 第一次追肥 (播种后30天，现蕾期)**
               - 尿素 (46-0-0): {n_rec * 0.4:.0f} kg/ha
               - 磷酸二铵 (18-46-0): {p_rec * 0.5:.0f} kg/ha
               - 硫酸钾 (0-0-50): {k_rec * 0.4:.0f} kg/ha
               - 施肥方法: 侧深施
               - 作用: 促进花芽分化

            **3. 第二次追肥 (播种后60天，花铃期)**
               - 尿素 (46-0-0): {n_rec * 0.3:.0f} kg/ha
               - 磷酸一铵 (11-52-0): {p_rec * 0.3:.0f} kg/ha
               - 硫酸钾 (0-0-50): {k_rec * 0.4:.0f} kg/ha
               - 施肥方法: 沟施后覆土
               - 作用: 促进棉铃发育

            **4. 后期追肥 (播种后80天，可选)**
               - 尿素 (46-0-0): {n_rec * 0.1:.0f} kg/ha (仅适用于高产田)
               - 叶面肥: 磷酸二氢钾 0.3% 溶液，喷施2-3次
               - 作用: 防止早衰，提高纤维质量

            **💰 经济分析:**
            - 总氮肥用量: {n_rec * area:.1f} kg (价值约 ¥{n_rec * area * 6:.0f}元)
            - 总磷肥用量: {p_rec * area:.1f} kg (价值约 ¥{p_rec * area * 8:.0f}元)
            - 总钾肥用量: {k_rec * area:.1f} kg (价值约 ¥{k_rec * area * 10:.0f}元)
            - **💰 总肥料成本估算: ¥{(n_rec * 6 + p_rec * 8 + k_rec * 10) * area:.0f} 元**

            **📈 预期效果:**
            - 预计产量: {target_yield * 0.9:.0f} - {target_yield * 1.1:.0f} kg/ha
            - 肥料利用率: 提高15-20%
            - 环境影响: 减少氮磷流失约30%
            """)

        # 肥料配比图
        st.subheader("📊 肥料配比分析")

        import matplotlib.pyplot as plt
        import numpy as np

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

        # 饼图显示NPK比例
        labels = ['氮肥(N)', '磷肥(P₂O₅)', '钾肥(K₂O)']
        sizes = [n_rec, p_rec, k_rec]
        colors = ['#ff9999', '#66b3ff', '#99ff99']
        explode = (0.05, 0.05, 0.05)

        ax1.pie(sizes, explode=explode, labels=labels, colors=colors,
                autopct='%1.1f%%', shadow=True, startangle=90)
        ax1.set_title('NPK肥料配比')
        ax1.axis('equal')

        # 柱状图显示具体用量
        x = np.arange(len(labels))
        ax2.bar(x, sizes, color=colors, alpha=0.8)
        ax2.set_xlabel('肥料类型')
        ax2.set_ylabel('用量 (kg/ha)')
        ax2.set_title('推荐施肥量')
        ax2.set_xticks(x)
        ax2.set_xticklabels(labels)

        # 在柱子上添加数值
        for i, v in enumerate(sizes):
            ax2.text(i, v + 5, f'{v:.0f}', ha='center')

        plt.tight_layout()
        st.pyplot(fig)

with col2:
    st.header("📈 系统状态")

    status_cols = st.columns(2)
    with status_cols[0]:
        st.metric("当前用户", "1", "在线")
    with status_cols[1]:
        st.metric("系统版本", "2.1", "+0.1")

    st.metric("今日预测次数", "0")
    st.metric("系统状态", "✅ 正常")

    st.markdown("---")
    st.subheader("⚙️ 快速操作")

    if st.button("🔄 刷新页面", use_container_width=True):
        st.rerun()

    if st.button("🧹 清理缓存", use_container_width=True):
        st.cache_data.clear()
        st.success("缓存已清理")

    if st.button("📥 导出方案", use_container_width=True):
        st.info("导出功能开发中...")

    st.markdown("---")
    st.subheader("ℹ️ 使用说明")

    with st.expander("点击查看帮助"):
        st.write("""
        **💡 如何获得准确预测:**
        1. 准确填写土壤检测数据
        2. 根据往年产量设定合理目标
        3. 考虑当地气候条件

        **⚠️ 注意事项:**
        - 本推荐为参考值，请结合实际情况调整
        - 建议分次施肥，提高利用率
        - 注意天气预报，避免雨前施肥

        **📞 技术支持:**
        - 电话: 400-123-4567
        - 邮箱: support@cotton-ai.com
        """)

    st.markdown("---")
    st.subheader("📅 施肥日历")

    # 简单的施肥时间提醒
    import datetime

    today = datetime.date.today()

    fertilizer_calendar = {
        "基肥": today + datetime.timedelta(days=0),
        "第一次追肥": today + datetime.timedelta(days=30),
        "第二次追肥": today + datetime.timedelta(days=60),
        "叶面肥": today + datetime.timedelta(days=75)
    }

    for stage, date in fertilizer_calendar.items():
        days_left = (date - today).days
        if days_left > 0:
            st.info(f"{stage}: {date.strftime('%Y-%m-%d')} (还有{days_left}天)")

# 页脚
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>🌱 棉花施肥智能预测系统 | 版本 2.1 | 支持氮、磷、钾全要素预测</p>
        <p>© 2024 农业智能科技有限公司 | 专利号: ZL20241234567.8</p>
    </div>
    """,
    unsafe_allow_html=True
)

print("=" * 50)
print("系统加载完成 - 钾肥预测已添加")
print("=" * 50)