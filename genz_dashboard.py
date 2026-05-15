import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Setting up the page config
st.set_page_config(
    page_title="✨ The Ultimate GenZ Vibe Check Dashboard ✨",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for that aesthetic ✨
st.markdown("""
<style>
    .main {
        background-color: #0d1117;
        color: #e6edf3;
        font-family: 'Inter', sans-serif;
    }
    h1, h2, h3 {
        color: #a371f7 !important;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
    }
    .stMetric {
        background: linear-gradient(135deg, #1f6feb 0%, #a371f7 100%);
        border-radius: 15px;
        padding: 15px;
        box-shadow: 0 4px 15px rgba(163, 113, 247, 0.2);
    }
    div[data-testid="stMetricValue"] {
        color: white;
        font-size: 2rem !important;
        font-weight: bold;
    }
    div[data-testid="stMetricLabel"] {
        color: rgba(255, 255, 255, 0.8) !important;
        font-size: 1rem !important;
    }
    .hinglish-box {
        background: rgba(46, 160, 67, 0.1);
        border-left: 5px solid #2ea043;
        padding: 15px;
        border-radius: 0 10px 10px 0;
        margin-bottom: 20px;
    }
    .english-box {
        background: rgba(88, 166, 255, 0.1);
        border-left: 5px solid #58a6ff;
        padding: 15px;
        border-radius: 0 10px 10px 0;
        margin-bottom: 20px;
    }
    .card {
        background: #161b22;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #30363d;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

st.title("✨ The Ultimate GenZ Vibe Check Dashboard 🔮")

st.markdown("""
### Yo! Welcome to the Vibe Check Central! 🚀
We're analyzing a totally random dataset about **Social Media Clout vs. Mental Peace**. Let's see if being chronically online is actually ruining our vibes or just a myth.
""")

# --- EXPLANATION SECTION ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="english-box">
        <h4>🇬🇧 English Explanation</h4>
        <p><b>Real-life Use Case:</b> Imagine you want to know if spending more hours scrolling on TikTok affects your overall mood and 'aesthetic score' among friends. This dashboard takes random data points like daily screen time, iced coffees, snapchat streaks, water intake, and social battery to calculate a 'Vibe Score'. Machine Learning uses data like this to find patterns—for instance, figuring out the perfect balance of screen time and hydration to keep you happy but still informed!</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="hinglish-box">
        <h4>🇮🇳 Hinglish Explanation (Desi Vibe)</h4>
        <p><b>Real-life Use Case:</b> Socho tumhe check karna hai ki din bhar TikTok/Reels scroll karne se tumhara mood kaisa rehta hai. Ye dashboard random data use karta hai jaise tumhara screen time, kitni cold coffee pee, social battery level, aur tumhara 'Vibe Score' (matlab kitna chill feel kar rahe ho). Machine Learning aisi hi chizon ka pattern nikalta hai—jaise ML bata sakta hai ki kitna phone chalana aur paani peena theek hai taaki tumhara dimaag kharab na ho aur tum trend mein bhi raho! Sahi hai na?</p>
    </div>
    """, unsafe_allow_html=True)


# --- DATA GENERATION ---
st.markdown("---")
st.header("📊 The Data Drop (Interactive Space)")

@st.cache_data
def load_data(n_samples=200):
    np.random.seed(42)
    data = {
        'Hours on Reels/TikTok': np.random.uniform(1, 10, n_samples),
        'Cups of Iced Coffee': np.random.randint(0, 6, n_samples),
        'Aesthetic Level (1-10)': np.random.randint(4, 11, n_samples),
        'Sleep Quality': np.random.uniform(2, 9, n_samples),
        'Snapchat Streak (Days)': np.random.randint(0, 500, n_samples),
        'Water Intake (Liters)': np.random.uniform(0.5, 4.0, n_samples),
        'Social Battery (1-100)': np.random.randint(10, 101, n_samples),
        'Delusion Level (1-10)': np.random.randint(1, 11, n_samples)
    }
    df = pd.DataFrame(data)
    # The 'Vibe Score' is a somewhat logical combination + random noise
    df['Vibe Score'] = (df['Sleep Quality'] * 1.5) + (df['Aesthetic Level (1-10)'] * 0.5) - (df['Hours on Reels/TikTok'] * 0.8) + (df['Water Intake (Liters)'] * 0.5) + (df['Social Battery (1-100)'] * 0.05) - (df['Delusion Level (1-10)'] * 0.3) + np.random.normal(0, 2, n_samples)
    
    # Normalize vibe score to 0-100
    df['Vibe Score'] = (df['Vibe Score'] - df['Vibe Score'].min()) / (df['Vibe Score'].max() - df['Vibe Score'].min()) * 100
    df['Vibe Score'] = df['Vibe Score'].round(1)
    
    # Categorize vibe
    conditions = [
        (df['Vibe Score'] >= 80),
        (df['Vibe Score'] >= 50) & (df['Vibe Score'] < 80),
        (df['Vibe Score'] < 50)
    ]
    choices = ['Immaculate ✨', 'Mid 😐', 'Total Flop 💀']
    df['Vibe Status'] = np.select(conditions, choices, default='Unknown')
    
    return df

df = load_data()

# --- SIDEBAR INTERACTION ---
st.sidebar.title("🎛️ Tweak the Vibes")
st.sidebar.markdown("Filter the dataset to see specific trends!")

selected_vibe = st.sidebar.multiselect("Select Vibe Status:", options=df['Vibe Status'].unique(), default=df['Vibe Status'].unique())

st.sidebar.markdown("---")
st.sidebar.subheader("📱 Screen & Social")
screen_time_range = st.sidebar.slider("Hours on Reels/TikTok", min_value=1.0, max_value=10.0, value=(1.0, 10.0), step=0.5)
streak_range = st.sidebar.slider("Snapchat Streak (Days)", min_value=0, max_value=500, value=(0, 500), step=10)
social_battery_range = st.sidebar.slider("Social Battery (1-100)", min_value=10, max_value=100, value=(10, 100), step=5)

st.sidebar.markdown("---")
st.sidebar.subheader("😴 Health & Wellness")
sleep_range = st.sidebar.slider("Sleep Quality", min_value=2.0, max_value=9.0, value=(2.0, 9.0), step=0.5)
coffee_range = st.sidebar.slider("Cups of Iced Coffee", min_value=0, max_value=5, value=(0, 5))
water_range = st.sidebar.slider("Water Intake (Liters)", min_value=0.5, max_value=4.0, value=(0.5, 4.0), step=0.5)

st.sidebar.markdown("---")
st.sidebar.subheader("✨ Vibes & Aesthetics")
aesthetic_range = st.sidebar.slider("Aesthetic Level (1-10)", min_value=4, max_value=10, value=(4, 10))
delusion_range = st.sidebar.slider("Delusion Level (1-10)", min_value=1, max_value=10, value=(1, 10))

filtered_df = df[
    (df['Vibe Status'].isin(selected_vibe)) &
    (df['Hours on Reels/TikTok'] >= screen_time_range[0]) & (df['Hours on Reels/TikTok'] <= screen_time_range[1]) &
    (df['Snapchat Streak (Days)'] >= streak_range[0]) & (df['Snapchat Streak (Days)'] <= streak_range[1]) &
    (df['Social Battery (1-100)'] >= social_battery_range[0]) & (df['Social Battery (1-100)'] <= social_battery_range[1]) &
    (df['Sleep Quality'] >= sleep_range[0]) & (df['Sleep Quality'] <= sleep_range[1]) &
    (df['Cups of Iced Coffee'] >= coffee_range[0]) & (df['Cups of Iced Coffee'] <= coffee_range[1]) &
    (df['Water Intake (Liters)'] >= water_range[0]) & (df['Water Intake (Liters)'] <= water_range[1]) &
    (df['Aesthetic Level (1-10)'] >= aesthetic_range[0]) & (df['Aesthetic Level (1-10)'] <= aesthetic_range[1]) &
    (df['Delusion Level (1-10)'] >= delusion_range[0]) & (df['Delusion Level (1-10)'] <= delusion_range[1])
]

# --- METRICS ---
m1, m2, m3, m4 = st.columns(4)
m1.metric(label="👥 Homies Analyzed", value=len(filtered_df))
m2.metric(label="📈 Avg Vibe Score", value=f"{filtered_df['Vibe Score'].mean():.1f}/100")
m3.metric(label="☕ Avg Coffees", value=f"{filtered_df['Cups of Iced Coffee'].mean():.1f}")
m4.metric(label="🔋 Avg Social Battery", value=f"{filtered_df['Social Battery (1-100)'].mean():.0f}%")

st.markdown("<br>", unsafe_allow_html=True)

# --- CHARTS ---
c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📱 Screen Time vs Vibe Score")
    fig1 = px.scatter(
        filtered_df, 
        x="Hours on Reels/TikTok", 
        y="Vibe Score", 
        color="Vibe Status",
        color_discrete_map={'Immaculate ✨': '#2ea043', 'Mid 😐': '#f1e05a', 'Total Flop 💀': '#f85149'},
        size="Aesthetic Level (1-10)",
        hover_data=['Cups of Iced Coffee']
    )
    fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#e6edf3")
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("☕ Coffee + Sleep = Aesthetic?")
    fig2 = px.density_heatmap(
        filtered_df, 
        x="Sleep Quality", 
        y="Aesthetic Level (1-10)", 
        marginal_x="histogram", 
        marginal_y="histogram"
    )
    fig2.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)", 
        font_color="#e6edf3",
        coloraxis_colorscale="Purples"
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.header("🕵️‍♂️ Sneak Peek at the Raw Data")
st.dataframe(
    filtered_df.style.background_gradient(cmap='Purples', subset=['Vibe Score']),
    use_container_width=True
)

st.markdown("""
<div style="text-align: center; margin-top: 50px; color: #8b949e;">
    Made with 💖 by your friendly AI. <br>
    <i>Remember: Touch grass sometimes. It's good for the vibe score! 🌿</i>
</div>
""", unsafe_allow_html=True)
