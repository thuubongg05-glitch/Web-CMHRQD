import streamlit as st
import os

# Phải gọi đầu tiên
st.set_page_config(page_title="AIDEOM-VN", layout="wide", page_icon="🇻🇳")

# Load CSS
with open("style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Mappings
MODULES = {
    "🏠 Trang chủ": "home",
    "M1. Cobb-Douglas Mở rộng (TFP & Động lực tăng trưởng)": "mod01_production",
    "M2. Phân bổ CĐS (LP Cơ bản)": "mod02_lp_simple",
    "M3. Lựa chọn Ngành ưu tiên (MCDM)": "mod03_mcdm",
    "M4. Phân bổ Đa vùng (LP Công bằng)": "mod04_lp_regional",
    "M5. Danh mục Dự án (MIP Knapsack)": "mod05_mip_knapsack",
    "M6. Xếp hạng Tỉnh/Thành (TOPSIS)": "mod06_topsis",
    "M7. Đa mục tiêu GDP vs Bất bình đẳng (NSGA-II)": "mod07_nsga2",
    "M8. Lộ trình Đầu tư Dài hạn (NLP Dynamic)": "mod08_nlp_dynamic",
    "M9. Tác động Thị trường Lao động (NetJob LP)": "mod09_labor",
    "M10. Ra quyết định trong Bất định (Stochastic LP)": "mod10_stochastic",
    "M11. Thích ứng Chính sách (Q-Learning RL)": "mod11_rl",
    "M12. Đồ án Tổng hợp (Integration & AIDEOM Index)": "mod12_integration"
}

def render_home():
    html_content = """
    <div class="hero-container">
        <div class="hero-content">
            <div class="hero-title">AIDEOM-VN</div>
            <div class="hero-subtitle">AI-Driven Economic Optimization Model for Vietnam</div>
            <div class="hero-desc">Mô phỏng, tối ưu hóa và đánh giá chính sách kinh tế số, AI, lao động và tăng trưởng bền vững cho Việt Nam.</div>
            <div class="hero-buttons">
                <a href="#" class="btn-primary">Khám phá mô hình</a>
                <a href="#" class="btn-outline">Xem phương pháp</a>
            </div>
        </div>
        <div class="hero-visual">
            <div class="abstract-grid"></div>
            <div class="abstract-node" style="top: 40px; right: 80px;"></div>
            <div class="abstract-node" style="bottom: 60px; right: 120px; width: 40px; height: 40px; background: var(--earth-red); box-shadow: 0 0 30px var(--earth-red);"></div>
            <div class="abstract-chart"></div>
        </div>
    </div>

    <div class="editorial-ticker">
        <div class="ticker-content">
            AI &middot; KINH TẾ SỐ &middot; TỐI ƯU HÓA &middot; CHÍNH SÁCH CÔNG &middot; LAO ĐỘNG &middot; TĂNG TRƯỞNG BỀN VỮNG &middot; 
            AI &middot; KINH TẾ SỐ &middot; TỐI ƯU HÓA &middot; CHÍNH SÁCH CÔNG &middot; LAO ĐỘNG &middot; TĂNG TRƯỞNG BỀN VỮNG
        </div>
    </div>

    <div class="grid-container">
        <!-- Module 1 -->
        <div class="module-card">
            <div class="card-icon">📈</div>
            <div class="card-label">MODULE 1</div>
            <div class="card-title">Hàm sản xuất Cobb-Douglas</div>
            <div class="card-desc">Phân rã tăng trưởng TFP & Vốn con người</div>
            <div class="card-tag">TFP</div>
        </div>
        <!-- Module 2 -->
        <div class="module-card">
            <div class="card-icon">⚖️</div>
            <div class="card-label">MODULE 2</div>
            <div class="card-title">Tối ưu phân bổ tuyến tính</div>
            <div class="card-desc">Phân bổ ngân sách chuyển đổi số</div>
            <div class="card-tag">LP</div>
        </div>
        <!-- Module 3 -->
        <div class="module-card">
            <div class="card-icon">🎯</div>
            <div class="card-label">MODULE 3</div>
            <div class="card-title">MCDM</div>
            <div class="card-desc">Lựa chọn ngành ưu tiên đầu tư</div>
            <div class="card-tag">MCDM</div>
        </div>
        <!-- Module 4 -->
        <div class="module-card">
            <div class="card-icon">🗺️</div>
            <div class="card-label">MODULE 4</div>
            <div class="card-title">LP Đa vùng</div>
            <div class="card-desc">Tối ưu hóa và đảm bảo công bằng vùng</div>
            <div class="card-tag">Regional LP</div>
        </div>
        <!-- Module 5 -->
        <div class="module-card">
            <div class="card-icon">💼</div>
            <div class="card-label">MODULE 5</div>
            <div class="card-title">MIP Knapsack</div>
            <div class="card-desc">Lựa chọn danh mục dự án chiến lược</div>
            <div class="card-tag">MIP</div>
        </div>
        <!-- Module 6 -->
        <div class="module-card">
            <div class="card-icon">🏆</div>
            <div class="card-label">MODULE 6</div>
            <div class="card-title">TOPSIS</div>
            <div class="card-desc">Xếp hạng năng lực cạnh tranh vùng</div>
            <div class="card-tag">TOPSIS</div>
        </div>
    </div>

    <div class="statement-section">
        <div class="statement-text">Dữ liệu tốt hơn.<br>Chính sách chính xác hơn.<br>Tăng trưởng bền vững hơn.</div>
        <div class="statement-sub">AIDEOM-VN kết hợp mô hình định lượng, tối ưu hóa toán học và AI để hỗ trợ phân tích chính sách kinh tế trong bối cảnh chuyển đổi số.</div>
        <div class="stickers-container">
            <div class="sticker">AI POLICY</div>
            <div class="sticker">ECONOMIC MODEL</div>
            <div class="sticker">VIETNAM 2030</div>
            <div class="sticker">OPTIMIZATION</div>
        </div>
    </div>

    <div class="steps-section">
        <div class="steps-title editorial-font">Quy trình Phân tích</div>
        <div class="steps-grid">
            <div class="step-card">
                <div class="step-number">1</div>
                <div class="step-title">Nhập dữ liệu</div>
                <div class="step-desc">Cung cấp bộ thông số kinh tế vĩ mô và vi mô.</div>
            </div>
            <div class="step-card">
                <div class="step-number">2</div>
                <div class="step-title">Chọn mô hình</div>
                <div class="step-desc">Lựa chọn các bài toán tối ưu (LP, MIP, NLP).</div>
            </div>
            <div class="step-card">
                <div class="step-number">3</div>
                <div class="step-title">Tối ưu & mô phỏng</div>
                <div class="step-desc">AI tính toán các kịch bản và biến động.</div>
            </div>
            <div class="step-card">
                <div class="step-number">4</div>
                <div class="step-title">Xuất khuyến nghị</div>
                <div class="step-desc">Đưa ra chính sách và lộ trình tối ưu nhất.</div>
            </div>
        </div>
    </div>

    <div class="giant-footer">
        <h1 class="giant-text">AIDEOM-VN</h1>
        <div class="footer-sub">AI-Driven Economic Optimization Model for Vietnam &middot; Version 1.0</div>
    </div>
    """
    st.markdown(html_content, unsafe_allow_html=True)

# Layout: Sidebar
st.sidebar.markdown('<div class="sidebar-logo">AIDEOM-VN</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="sidebar-tagline">AI Economic Policy Lab</div>', unsafe_allow_html=True)

st.sidebar.markdown('''
<div class="sidebar-badges">
    <span class="sidebar-badge">Research</span>
    <span class="sidebar-badge">Policy</span>
    <span class="sidebar-badge">Optimization</span>
</div>
''', unsafe_allow_html=True)

selection = st.sidebar.selectbox("🧭 ĐIỀU HƯỚNG", list(MODULES.keys()))

st.sidebar.markdown('''
<div class="sidebar-mini-card">
    Mô hình hỗ trợ phân tích chính sách kinh tế số, AI và tăng trưởng bền vững.
</div>
<div class="sidebar-version">AIDEOM-VN v1.0</div>
''', unsafe_allow_html=True)

page = MODULES[selection]

if page == "home":
    render_home()
else:
    # Dynamically import module and run
    try:
        module = __import__(f"modules.{page}", fromlist=["run"])
        module.run()
    except Exception as e:
        st.error(f"Module `{page}` chưa được implement hoặc có lỗi.")
        st.exception(e)
