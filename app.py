import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Financial Literacy Dashboard", layout="wide")

st.title("📊 Financial Literacy Survey Dashboard")
st.markdown("An interactive dashboard exploring demographic patterns, financial domains, and response correlations.")

# Sidebar file loader
st.sidebar.header("Configuration")
uploaded_file = st.sidebar.file_saver = st.sidebar.file_uploader("Upload cleaned_survey_data.csv", type=["csv"])

if uploaded_file is not None:
    df_processed = pd.read_csv(uploaded_file)
else:
    st.warning("Please upload the 'cleaned_survey_data.csv' file generated in your Colab session to preview the dashboard.")
    st.stop()

# Predefined columns from analysis
score_cols = ['DP_Score', 'IB_Score', 'FD_Score', 'DFL_Score']
question_cols = [col for col in df_processed.columns if col.startswith(('dp_q', 'ib_q', 'fd_q', 'dfl_q'))]

# Tabs for structured visualization
tab1, tab2, tab3, tab4 = st.tabs(["Demographics", "Financial Domains", "Question Analysis", "Correlations"])

with tab1:
    st.header("👤 Demographics Overview")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig1 = px.pie(df_processed, names='Gender', title='Gender Distribution', hole=0.4)
        fig1.update_traces(textinfo='percent+label')
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        fig2 = px.bar(df_processed['Educational_Level'].value_counts().reset_index(),
                      x='Educational_Level', y='count', title='Educational Level', text='count')
        st.plotly_chart(fig2, use_container_width=True)
        
    with col3:
        income_counts = df_processed['Monthly_Allowance_Income'].value_counts().reset_index()
        fig3 = px.bar(income_counts, x='Monthly_Allowance_Income', y='count', 
                      color='Monthly_Allowance_Income', title='Monthly Income/Allowance')
        fig3.update_layout(showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

with tab2:
    st.header("📈 Financial Domains Performance")
    
    # Overall Averages
    domain_means = df_processed[score_cols].mean().reset_index()
    domain_means.columns = ['Domain', 'Average Score']
    fig_domains = px.bar(domain_means, x='Domain', y='Average Score', color='Domain', 
                         text_auto='.2f', title='Average Score Across Financial Domains')
    st.plotly_chart(fig_domains, use_container_width=True)
    
    # Breakdown Selectors
    st.subheader("Compare Domains by Demographics")
    demographic_choice = st.selectbox("Select Demographic Segment:", ['Gender', 'Educational_Level', 'Monthly_Allowance_Income'])
    
    group_scores = df_processed.groupby(demographic_choice)[score_cols].mean().reset_index()
    fig_breakdown = px.bar(group_scores, x=demographic_choice, y=score_cols, barmode='group', 
                           title=f'Financial Domain Scores by {demographic_choice}')
    st.plotly_chart(fig_breakdown, use_container_width=True)

with tab3:
    st.header("💬 Question-level Averages")
    question_avg = df_processed[question_cols].mean().reset_index()
    question_avg.columns = ['Question', 'Average Response']
    fig_questions = px.bar(question_avg, x='Question', y='Average Response', color='Average Response',
                           title='Average Response for Each Survey Question', text_auto='.2f')
    fig_questions.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_questions, use_container_width=True)

with tab4:
    st.header("🔗 Correlation Analysis")
    corr = df_processed[score_cols + ['Overall_Score']].corr()
    fig_corr = px.imshow(corr, text_auto='.2f', color_continuous_scale='RdBu_r',
                         title='Financial Literacy Correlation Heatmap')
    st.plotly_chart(fig_corr, use_container_width=True)
