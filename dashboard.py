import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
from src.agent import WaterIntakeAgent
from src.database import get_intake_history, log_intake

# Page configuration
st.set_page_config(
    page_title="AI Water Intake Tracker",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #5a6fd8 0%, #6a4190 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False
if "current_user" not in st.session_state:
    st.session_state.current_user = "default_user"

# Welcome Section
if not st.session_state.tracker_started:
    st.markdown("""
    <div class="main-header">
        <h1>💧 AI-Powered Water Intake Tracker</h1>
        <p style="font-size: 1.2rem; margin-top: 1rem;">
            Stay hydrated with intelligent AI assistance. Track your daily water intake, 
            get personalized feedback, and maintain optimal hydration effortlessly.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Your Hydration Journey", use_container_width=True):
            st.session_state.tracker_started = True
            st.rerun()

else:
    # Main Dashboard
    st.markdown("""
    <div class="main-header">
        <h1>💧 Water Intake Dashboard</h1>
        <p style="font-size: 1.1rem; margin-top: 0.5rem;">
            Track your hydration and get AI-powered insights
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for user input
    with st.sidebar:
        st.markdown("### 📝 Log Your Water Intake")
        
        # User ID input
        user_id = st.text_input(
            "👤 User ID", 
            value=st.session_state.current_user,
            help="Enter a unique identifier for yourself"
        )
        st.session_state.current_user = user_id
        
        # Water intake input
        intake_ml = st.number_input(
            "💧 Water Intake (ml)", 
            min_value=0, 
            max_value=5000,
            value=250,
            step=50,
            help="Enter the amount of water you consumed"
        )
        
        # Log intake button
        if st.button("📊 Log Intake", use_container_width=True):
            if intake_ml > 0:
                try:
                    log_intake(user_id, intake_ml)
                    st.success(f"✅ Successfully logged {intake_ml} ml of water!")
                    st.balloons()
                except Exception as e:
                    st.error(f"❌ Error logging intake: {str(e)}")
            else:
                st.error("⚠️ Please enter a valid intake amount")
        
        st.markdown("---")
        
        # AI Hydration Assistant
        st.markdown("### 🤖 AI Hydration Assistant")
        if st.button("🧠 Get AI Feedback", use_container_width=True):
            if intake_ml > 0:
                with st.spinner("🤖 AI is analyzing your hydration..."):
                    try:
                        agent = WaterIntakeAgent()
                        feedback = agent.analyze_intake(intake_ml)
                        st.info(f"💡 **AI Feedback:**\n\n{feedback}")
                    except Exception as e:
                        st.error(f"❌ Error getting AI feedback: {str(e)}")
            else:
                st.warning("⚠️ Please enter your water intake first")
        
        st.markdown("---")
        
        # Settings
        st.markdown("### ⚙️ Settings")
        if st.button("🔄 Reset Dashboard", use_container_width=True):
            st.session_state.tracker_started = False
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Today's Summary
        st.markdown("### 📊 Today's Summary")
        
        # Get today's data
        today = datetime.now().strftime("%Y-%m-%d")
        history = get_intake_history(user_id)
        
        if history:
            # Filter today's entries
            today_entries = [entry for entry in history if entry[1] == today]
            today_total = sum(entry[0] for entry in today_entries)
            
            # Create metrics
            col1_1, col1_2, col1_3 = st.columns(3)
            
            with col1_1:
                st.markdown("""
                <div class="metric-card">
                    <h3 style="color: #667eea; margin-bottom: 0.5rem;">💧 Today's Intake</h3>
                    <h2 style="color: #333; margin: 0;">{today_total} ml</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with col1_2:
                st.markdown("""
                <div class="metric-card">
                    <h3 style="color: #667eea; margin-bottom: 0.5rem;">🎯 Daily Goal</h3>
                    <h2 style="color: #333; margin: 0;">2000 ml</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with col1_3:
                progress = min(today_total / 2000, 1.0)
                st.markdown("""
                <div class="metric-card">
                    <h3 style="color: #667eea; margin-bottom: 0.5rem;">📈 Progress</h3>
                    <h2 style="color: #333; margin: 0;">{:.1%}</h2>
                </div>
                """, unsafe_allow_html=True)
                
                # Progress bar
                st.progress(progress)
            
            # Weekly Chart
            st.markdown("### 📈 Weekly Trend")
            
            # Get last 7 days
            dates = [(datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]
            dates.reverse()
            
            weekly_data = []
            for date in dates:
                day_entries = [entry for entry in history if entry[1] == date]
                day_total = sum(entry[0] for entry in day_entries)
                weekly_data.append({"Date": date, "Intake (ml)": day_total})
            
            if weekly_data:
                df_weekly = pd.DataFrame(weekly_data)
                fig = px.line(
                    df_weekly, 
                    x="Date", 
                    y="Intake (ml)",
                    title="Water Intake Over the Last 7 Days",
                    markers=True,
                    line_shape="linear"
                )
                fig.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    xaxis_title="Date",
                    yaxis_title="Water Intake (ml)"
                )
                st.plotly_chart(fig, use_container_width=True)
        
        else:
            st.info("📝 No water intake data yet. Start logging your intake to see your progress!")
    
    with col2:
        # Recent History
        st.markdown("### 📋 Recent History")
        
        if history:
            # Get last 10 entries
            recent_history = history[-10:] if len(history) > 10 else history
            
            # Create a more detailed dataframe
            df_recent = pd.DataFrame(recent_history, columns=["Intake (ml)", "Date"])
            df_recent["Date"] = pd.to_datetime(df_recent["Date"])
            df_recent = df_recent.sort_values("Date", ascending=False)
            
            # Display with better formatting
            for _, row in df_recent.iterrows():
                st.markdown(f"""
                <div style="background: white; padding: 0.8rem; border-radius: 8px; margin: 0.5rem 0; 
                            border-left: 3px solid #667eea; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
                    <strong>{row['Intake (ml)']} ml</strong> on {row['Date'].strftime('%b %d')}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📝 No history available yet")
        
        # Hydration Tips
        st.markdown("### 💡 Hydration Tips")
        st.markdown("""
        - 🚰 Drink 8 glasses (2L) of water daily
        - 🌅 Start your day with a glass of water
        - 🏃‍♂️ Increase intake during exercise
        - 🍎 Eat water-rich fruits and vegetables
        - ⏰ Set reminders to stay hydrated
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        💧 Stay hydrated, stay healthy! | AI-Powered Water Intake Tracker
    </div>
    """, unsafe_allow_html=True)  