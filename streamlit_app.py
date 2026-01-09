"""
Streamlit frontend for Voice Spoofing Detection.
Premium cyber-inspired UI for uploading audio and visualizing predictions.
"""

from typing import Optional

import os
from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from io import BytesIO

# Configuration
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
RESULTS_CSV = "results.csv"
RESULTS_XLSX = "results.xlsx"

# Page configuration
st.set_page_config(
    page_title="Voice Spoofing Detection",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Futuristic cyber-styled CSS
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@300;400;500;600;700&display=swap');

:root {
    --primary:#6C63FF;
    --secondary:#3E3B92;
    --dark:#1A1A2E;
    --neon:#4CC9F0;
    --glass:rgba(255,255,255,0.15);
    --text:#E3E8FF;
}

.stApp {
    background: radial-gradient(circle at 15% 20%, rgba(108,99,255,0.35), transparent 35%),
                radial-gradient(circle at 85% 10%, rgba(76,201,240,0.25), transparent 30%),
                linear-gradient(135deg, #090812 0%, #1A1A2E 45%, #1c1b34 100%);
    color: var(--text);
    font-family: 'Poppins', sans-serif;
}


.main .block-container {
    padding: 2rem 2.5rem 3.5rem;
    max-width: 1200px;
}

.hero-banner {
    background: linear-gradient(120deg, rgba(108,99,255,0.92), rgba(62,59,146,0.85));
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 28px;
    padding: 2.5rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 25px 60px rgba(10,6,40,0.55);
    animation: float 6s ease-in-out infinite;
}

.hero-banner:before,
.hero-banner:after {
    content:"";
    position:absolute;
    width:180px;
    height:180px;
    border-radius:50%;
    background:rgba(76,201,240,0.25);
    filter: blur(30px);
}
.hero-banner:before { top:-40px; right:-40px; }
.hero-banner:after { bottom:-60px; left:-20px; }

.hero-content {
    position: relative;
    z-index: 2;
}

.hero-eyebrow {
    text-transform: uppercase;
    letter-spacing: 0.35em;
    font-size: 0.8rem;
    color: var(--neon);
    margin-bottom: 0.5rem;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
}

.hero-eyebrow:before {
    content:"";
    width:36px;
    height:2px;
    background: var(--neon);
    display:inline-block;
}

.hero-title {
    font-size: clamp(2.6rem, 5vw, 3.8rem);
    font-weight: 700;
    margin-bottom: 1rem;
    line-height: 1.2;
    color:#fff;
}

.hero-subtitle {
    font-size: 1.1rem;
    color: rgba(255,255,255,0.8);
    max-width: 540px;
}

.glass-panel {
    background: var(--glass);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 24px;
    padding: 1.8rem;
    backdrop-filter: blur(18px);
    box-shadow: 0 20px 45px rgba(0,0,0,0.35);
    margin-bottom: 1.5rem;
    animation: fadeSlide 0.8s ease;
}

.glass-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 22px;
    padding: 1.25rem;
    backdrop-filter: blur(14px);
    transition: all 0.35s ease;
    position: relative;
    overflow: hidden;
}

.glass-card:before {
    content:"";
    position:absolute;
    inset:0;
    border-radius: inherit;
    background: linear-gradient(120deg, rgba(108,99,255,0.15), transparent);
    opacity:0;
    transition: 0.4s;
}

.glass-card:hover {
    transform: translateY(-8px) scale(1.01);
    border-color: rgba(76,201,240,0.5);
    box-shadow: 0 25px 60px rgba(14,11,40,0.55);
}
.glass-card:hover:before { opacity:1; }

.card-icon {
    width:46px;
    height:46px;
    border-radius: 14px;
    background: rgba(76,201,240,0.15);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:1.35rem;
    color: var(--neon);
    margin-bottom: 0.75rem;
}

.section-header {
    display:flex;
    align-items:center;
    justify-content:space-between;
    margin-bottom: 1rem;
}

.section-header h3 {
    margin:0;
    font-size:1.4rem;
    color:#fff;
}

.section-header span {
    font-size:0.9rem;
    letter-spacing:0.12em;
    text-transform:uppercase;
    color:rgba(255,255,255,0.65);
}

.neon-pill {
    border-radius:999px;
    padding:0.35rem 0.9rem;
    font-size:0.8rem;
    letter-spacing:0.18em;
    color:var(--neon);
    border:1px solid rgba(76,201,240,0.6);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #131327 0%, #1A1A2E 60%, #131327 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
    box-shadow: 15px 0 50px rgba(0,0,0,0.45);
    color: #ffffff !important;
}

/* Force all sidebar text to be white */
[data-testid="stSidebar"],
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] label {
    color: #ffffff !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

.sidebar-brand {
    padding: 0 1rem 1.5rem;
}

.sidebar-brand h2 {
    font-size: 1.4rem;
    margin:0;
    color:#fff;
}

.sidebar-brand p {
    color: rgba(255,255,255,0.7);
    font-size:0.85rem;
    margin:0.2rem 0 0;
}

.sidebar-cta {
    margin:1.5rem 1rem 0;
    padding:1rem;
    border-radius:18px;
    border:1px dashed rgba(255,255,255,0.25);
    background: rgba(108,99,255,0.15);
    text-align:center;
    animation: glow 4s linear infinite;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label {
    background: rgba(255,255,255,0.05);
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.15);
    padding: 0.85rem 1rem;
    margin-bottom: 0.5rem;
    transition: all 0.3s ease;
    color: #ffffff !important;
    font-weight:500;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [data-baseweb="radio"] label:hover {
    border-color: var(--neon);
    box-shadow: 0 8px 18px rgba(76,201,240,0.25);
}

/* Force all text in sidebar navigation to be white */
[data-testid="stSidebar"] [data-baseweb="radio"] label,
[data-testid="stSidebar"] [data-baseweb="radio"] label *,
[data-testid="stSidebar"] [data-baseweb="radio"] label div,
[data-testid="stSidebar"] [data-baseweb="radio"] label span,
[data-testid="stSidebar"] [data-baseweb="radio"] label p,
[data-testid="stSidebar"] [data-baseweb="radio"] label div[data-baseweb="typo"],
[data-testid="stSidebar"] [data-baseweb="radio"] label > div,
[data-testid="stSidebar"] [data-baseweb="radio"] label > div > div {
    color: #ffffff !important;
    font-weight: 600 !important;
    letter-spacing: 0.02em;
    opacity: 1 !important;
}

/* Target the text content directly */
[data-testid="stSidebar"] [data-baseweb="radio"] [role="radio"] + div,
[data-testid="stSidebar"] [data-baseweb="radio"] [role="radio"] ~ div {
    color: #ffffff !important;
}

/* Ensure all nested elements are white */
[data-testid="stSidebar"] [data-baseweb="radio"] label * {
    color: #ffffff !important;
}

.stButton>button, .stDownloadButton>button {
    border: 1px solid rgba(76,201,240,0.6);
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    color:#fff;
    border-radius: 999px;
    padding:0.65rem 1.8rem;
    font-weight:600;
    letter-spacing:0.05em;
    text-transform:uppercase;
    transition: all 0.25s ease;
    box-shadow:0 15px 30px rgba(108,99,255,0.35);
    animation: pulseGlow 4s infinite;
}

.stButton>button:hover, .stDownloadButton>button:hover {
    transform: translateY(-3px) scale(1.01);
    box-shadow:0 25px 40px rgba(76,201,240,0.35);
}

.stButton>button:focus-visible {
    outline: none;
    border-color: var(--neon);
    box-shadow:0 0 0 3px rgba(76,201,240,0.35);
}

.stTabs [role="tab"] {
    background: rgba(255,255,255,0.06);
    border-radius: 999px;
    padding:0.4rem 1.2rem;
    color: rgba(255,255,255,0.6);
    border:1px solid transparent;
}

.stTabs [aria-selected="true"] {
    color:#fff;
    border-color: rgba(76,201,240,0.7);
    background: rgba(76,201,240,0.15);
}

.stPlotlyChart {
    background: transparent !important;
}

audio {
    filter: drop-shadow(0 15px 30px rgba(0,0,0,0.45));
}

/* Make all metric values and labels white */
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"],
[data-testid="stMetricDelta"],
.stMetric,
.stMetric > div,
.stMetric > div > div,
.stMetric label,
.stMetric p,
.stMetric span {
    color: #ffffff !important;
}

/* Make all text in result page white */
.main .block-container [data-testid="stMetricContainer"],
.main .block-container [data-testid="stMetricValue"],
.main .block-container [data-testid="stMetricLabel"],
.main .block-container [data-testid="stMetricDelta"] {
    color: #ffffff !important;
}

/* Ensure metric containers show white text */
[data-testid="stMetricContainer"] * {
    color: #ffffff !important;
}

/* Make all main content text white */
.main .block-container p,
.main .block-container h1,
.main .block-container h2,
.main .block-container h3,
.main .block-container h4,
.main .block-container h5,
.main .block-container h6,
.main .block-container span,
.main .block-container div {
    color: #ffffff !important;
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-12px); }
    100% { transform: translateY(0px); }
}

@keyframes pulseGlow {
    0%,100% { box-shadow: 0 0 20px rgba(108,99,255,0.35); }
    50% { box-shadow: 0 0 35px rgba(76,201,240,0.55); }
}

@keyframes fadeSlide {
    from { opacity:0; transform: translateY(20px); }
    to { opacity:1; transform: translateY(0); }
}

@keyframes glow {
    0%,100% { border-color: rgba(108,99,255,0.5); }
    50% { border-color: rgba(76,201,240,0.7); }
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Session defaults
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "user_id" not in st.session_state:
    st.session_state["user_id"] = None
if "audio_bytes" not in st.session_state:
    st.session_state["audio_bytes"] = None
if "audio_name" not in st.session_state:
    st.session_state["audio_name"] = None
if "last_result" not in st.session_state:
    st.session_state["last_result"] = None
if "realtime_results" not in st.session_state:
    st.session_state["realtime_results"] = []
if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Home"


def goto(page: str) -> None:
    """Simplified navigation helper."""
    st.session_state["nav_page"] = page
    try:
        st.rerun()
    except AttributeError:
        st.experimental_rerun()


def render_section_header(title: str, subtitle: str = "", badge: Optional[str] = None) -> None:
    badge_html = f'<span class="neon-pill">{badge}</span>' if badge else ""
    st.markdown(
        f"""
        <div class="section-header">
            <div>
                {badge_html}
                <h3>{title}</h3>
                <span>{subtitle}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def glass_card(title: str, body: str, icon: str = "🔐", footer: Optional[str] = None) -> None:
    footer_html = f"<p style='margin:0;color:rgba(255,255,255,0.6);'>{footer}</p>" if footer else ""
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-icon">{icon}</div>
            <h4 style="margin-bottom:0.35rem;">{title}</h4>
            <p style="margin-bottom:0.65rem;color:rgba(255,255,255,0.75);">{body}</p>
            {footer_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def stylize_plot(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E3E8FF"),
        margin=dict(l=0, r=0, t=40, b=10),
    )
    return fig


def call_predict(
    audio_bytes: bytes,
    filename: str,
    api_key: Optional[str] = None,
    invert: bool = False,
    threshold: Optional[float] = None,
) -> dict:
    """Call the backend prediction API."""
    try:
        files = {"audio_file": (filename, audio_bytes, "audio/wav")}
        params = {}
        if invert:
            params["invert"] = "true"
        if threshold is not None:
            params["threshold"] = str(threshold)
        headers = {"X-API-Key": api_key} if api_key else {}
        response = requests.post(
            f"{API_URL}/predict",
            files=files,
            params=params,
            headers=headers,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as exc:
        if hasattr(exc, "response") and exc.response is not None:
            try:
                error_detail = exc.response.json().get("detail", str(exc))
            except Exception:
                error_detail = exc.response.text
            raise Exception(f"{exc.response.status_code} Server Error: {error_detail}")
        raise Exception(f"Prediction failed: {exc}") from exc


def log_result_to_excel(result_dict: dict) -> None:
    """Persist predictions for audit/history."""
    try:
        df = pd.DataFrame(
            [
                {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "user_id": st.session_state.get("user_id", "unknown"),
                    "filename": result_dict.get("filename", "unknown"),
                    "prediction": result_dict.get("prediction", "unknown"),
                    "confidence": result_dict.get("confidence", 0.0),
                    "spoof_probability": result_dict.get("spoof_probability", 0.0),
                    "api_backend": result_dict.get("api_backend", API_URL),
                }
            ]
        )
        if os.path.exists(RESULTS_CSV):
            existing = pd.read_csv(RESULTS_CSV)
            df = pd.concat([existing, df], ignore_index=True)
        df.to_csv(RESULTS_CSV, index=False)
        try:
            df.to_excel(RESULTS_XLSX, index=False, engine="openpyxl")
        except Exception:
            pass
    except Exception as exc:
        st.error(f"Error logging result: {exc}")


def load_results_df() -> Optional[pd.DataFrame]:
    try:
        if os.path.exists(RESULTS_CSV):
            return pd.read_csv(RESULTS_CSV)
    except Exception:
        pass
    return None


def generate_single_prediction_pdf(result_data: dict, user_id: str = "Unknown") -> bytes:
    """Generate a PDF report for a single prediction."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#6C63FF'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#4CC9F0'),
        spaceAfter=12,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6
    )
    
    # Title
    title = Paragraph("Voice Spoofing Detection Report", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # User Information
    user_info = Paragraph(f"<b>User ID:</b> {user_id}", normal_style)
    elements.append(user_info)
    elements.append(Spacer(1, 0.1*inch))
    
    timestamp = Paragraph(f"<b>Analysis Date:</b> {result_data.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}", normal_style)
    elements.append(timestamp)
    elements.append(Spacer(1, 0.3*inch))
    
    # Prediction Details
    heading = Paragraph("Prediction Details", heading_style)
    elements.append(heading)
    elements.append(Spacer(1, 0.1*inch))
    
    # Prepare prediction data
    prediction_data = [
        ["Filename", result_data.get("filename", "N/A")],
        ["Prediction", result_data.get("prediction", "N/A").upper()],
        ["Confidence", f"{result_data.get('confidence', 0) * 100:.2f}%"],
        ["Spoof Probability", f"{result_data.get('spoof_probability', 0) * 100:.2f}%"],
        ["Real Probability", f"{(1 - result_data.get('spoof_probability', 0)) * 100:.2f}%"]
    ]
    
    prediction_table = Table(prediction_data, colWidths=[2.5*inch, 2.5*inch])
    prediction_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#4CC9F0')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.black),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    elements.append(prediction_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Result Interpretation
    prediction = result_data.get("prediction", "").lower()
    confidence = result_data.get("confidence", 0)
    
    interpretation_heading = Paragraph("Result Interpretation", heading_style)
    elements.append(interpretation_heading)
    elements.append(Spacer(1, 0.1*inch))
    
    if prediction == "real":
        interpretation_text = f"This audio sample has been classified as <b>REAL</b> (authentic human voice) with {confidence * 100:.2f}% confidence. " \
                             f"The analysis indicates a low probability of spoofing ({result_data.get('spoof_probability', 0) * 100:.2f}%)."
    else:
        interpretation_text = f"This audio sample has been classified as <b>SPOOF</b> (synthetic or manipulated voice) with {confidence * 100:.2f}% confidence. " \
                             f"The analysis indicates a high probability of spoofing ({result_data.get('spoof_probability', 0) * 100:.2f}%)."
    
    interpretation = Paragraph(interpretation_text, normal_style)
    elements.append(interpretation)
    elements.append(Spacer(1, 0.3*inch))
    
    # Footer
    footer = Paragraph(
        f"<i>Report generated by Voice Spoofing Detection System<br/>"
        f"Backend API: {API_URL}<br/>"
        f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</i>",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey, alignment=TA_CENTER)
    )
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


def generate_pdf_report(results_data: list, user_id: str = "Unknown") -> bytes:
    """Generate a PDF report from session results (for session history)."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#6C63FF'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#4CC9F0'),
        spaceAfter=12,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6
    )
    
    # Title
    title = Paragraph("Voice Spoofing Detection Report", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # User Information
    user_info = Paragraph(f"<b>User ID:</b> {user_id}", normal_style)
    elements.append(user_info)
    elements.append(Spacer(1, 0.1*inch))
    
    timestamp = Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style)
    elements.append(timestamp)
    elements.append(Spacer(1, 0.3*inch))
    
    # Results Table
    if results_data:
        heading = Paragraph("Session Results", heading_style)
        elements.append(heading)
        elements.append(Spacer(1, 0.1*inch))
        
        # Prepare table data
        table_data = [["Timestamp", "User ID", "Filename", "Prediction", "Confidence", "Spoof Probability"]]
        
        for result in results_data:
            table_data.append([
                result.get("timestamp", "N/A"),
                result.get("user_id", "N/A"),
                result.get("filename", "N/A"),
                result.get("prediction", "N/A").upper(),
                f"{result.get('confidence', 0) * 100:.2f}%",
                f"{result.get('spoof_probability', 0) * 100:.2f}%"
            ])
        
        # Create table
        table = Table(table_data, colWidths=[1.5*inch, 1*inch, 1.5*inch, 0.8*inch, 1*inch, 1.2*inch])
        table.setStyle(TableStyle([
            # Header row
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#6C63FF')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            # Data rows
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F5F5')]),
        ]))
        
        elements.append(table)
        elements.append(Spacer(1, 0.3*inch))
    
    # Summary Statistics
    if results_data:
        heading = Paragraph("Summary Statistics", heading_style)
        elements.append(heading)
        elements.append(Spacer(1, 0.1*inch))
        
        total_predictions = len(results_data)
        real_count = sum(1 for r in results_data if r.get("prediction", "").lower() == "real")
        spoof_count = total_predictions - real_count
        avg_confidence = sum(r.get("confidence", 0) for r in results_data) / total_predictions if results_data else 0
        avg_spoof_prob = sum(r.get("spoof_probability", 0) for r in results_data) / total_predictions if results_data else 0
        
        summary_data = [
            ["Total Predictions", str(total_predictions)],
            ["Real Detections", str(real_count)],
            ["Spoof Detections", str(spoof_count)],
            ["Average Confidence", f"{avg_confidence * 100:.2f}%"],
            ["Average Spoof Probability", f"{avg_spoof_prob * 100:.2f}%"]
        ]
        
        summary_table = Table(summary_data, colWidths=[2.5*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#4CC9F0')),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
            ('BACKGROUND', (1, 0), (1, -1), colors.white),
            ('TEXTCOLOR', (1, 0), (1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        
        elements.append(summary_table)
    
    # Footer
    elements.append(Spacer(1, 0.3*inch))
    footer = Paragraph(
        f"<i>Report generated by Voice Spoofing Detection System<br/>"
        f"Backend API: {API_URL}</i>",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey, alignment=TA_CENTER)
    )
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


# Authentication -----------------------------------------------------------------
def authenticate_user(user_id: str, password: str) -> bool:
    """
    Simple authentication function.
    In production, this should check against a database or secure storage.
    For demo purposes, we'll use a simple check.
    """
    # Simple demo authentication - replace with real authentication in production
    # Format: user_id should be alphanumeric, password should be at least 4 characters
    if not user_id or not password:
        return False
    if len(user_id.strip()) < 3:
        return False
    if len(password.strip()) < 4:
        return False
    # For demo: accept any valid format
    # In production, check against database
    return True


def render_login() -> None:
    """Render the login page."""
    st.markdown(
        """
        <div class="hero-banner" style="max-width: 500px; margin: 3rem auto;">
            <div class="hero-content">
                <p class="hero-eyebrow">Secure Access</p>
                <h1 class="hero-title" style="font-size: 2.5rem;">Login Required</h1>
                <p class="hero-subtitle">
                    Please enter your credentials to access the Voice Spoofing Detection System.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    with st.container():
        st.markdown('<div style="max-width: 450px; margin: 2rem auto;">', unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=False):
            st.markdown("### Enter Your Credentials")
            
            user_id = st.text_input(
                "ID Number",
                placeholder="Enter your ID number",
                help="Enter your unique identification number",
                key="login_user_id"
            )
            
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                help="Enter your password",
                key="login_password"
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                login_button = st.form_submit_button(
                    "🔐 Login",
                    use_container_width=True,
                    type="primary"
                )
            with col2:
                if st.form_submit_button("🔄 Clear", use_container_width=True):
                    st.session_state["login_user_id"] = ""
                    st.session_state["login_password"] = ""
                    st.rerun()
            
            if login_button:
                if authenticate_user(user_id, password):
                    st.session_state["authenticated"] = True
                    st.session_state["user_id"] = user_id.strip()
                    st.session_state["nav_page"] = "Home"
                    st.success(f"✅ Welcome, User ID: {st.session_state['user_id']}")
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Please check your ID number and password.")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Help text
        st.markdown(
            """
            <div style="max-width: 450px; margin: 2rem auto; padding: 1.5rem; background: rgba(255,255,255,0.05); border-radius: 16px;">
                <p style="color: rgba(255,255,255,0.7); margin: 0; font-size: 0.9rem;">
                    <strong>Note:</strong> For demo purposes, any valid ID (3+ characters) and password (4+ characters) will work.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# Page renderers -----------------------------------------------------------------
def render_home() -> None:
    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-content">
                <p class="hero-eyebrow">Realtime protection</p>
                <h1 class="hero-title">Voice Spoofing Detection System</h1>
                <p class="hero-subtitle">
                    Detect synthetic voices, deepfakes, and spoofed commands with a single upload.
                    Crafted for cyber teams who demand clarity, confidence, and speed.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Upload Audio", key="hero_upload_btn"):
            goto("Upload")
    with col2:
        st.caption("Need guidance? Jump to Prediction after you upload to launch analysis.")

    render_section_header("Mission Control", "Elite tooling for authentic communication", "FEATURES")
    cards = st.columns(3)
    with cards[0]:
        glass_card(
            "Adaptive Intelligence",
            "Multi-model ensemble compares acoustic fingerprints and linguistic cues in milliseconds.",
            "🧠",
            "Powered by transformers & wav2vec",
        )
    with cards[1]:
        glass_card(
            "Enterprise Ready",
            "Rate limiting, JWT/API key auth, and Prometheus metrics built-in.",
            "🛡️",
            "Secure-by-design controls",
        )
    with cards[2]:
        glass_card(
            "Explainable Output",
            "Confidence bands, thresholds, and retention-friendly audit trails.",
            "📊",
            "Analyst-approved clarity",
        )

    tabs = st.tabs(["Highlights", "How it works", "Security"])
    with tabs[0]:
        st.markdown(
            "- Upload any WAV/MP3 and get a forensic-grade verdict.\n"
            "- Visual dashboards surface anomaly spikes instantly.\n"
            "- Export sharable reports for SOC handoffs."
        )
    with tabs[1]:
        st.markdown("1️⃣ Preprocess audio → 2️⃣ Anti-spoof neural net → 3️⃣ Adaptive threshold → 4️⃣ Signed decision API.")
    with tabs[2]:
        st.markdown("Zero trust defaults, role-based secrets, and observability hooks keep deployments auditable.")

    # Removed decorative stock image to keep layout focused on application data


def render_upload() -> None:
    render_section_header("Upload Audio", "Securely analyze any short voice clip", "UPLOAD")
    uploaded_file = st.file_uploader(
        "Drop your audio file",
        type=["wav", "mp3", "m4a", "flac", "ogg", "aac", "mp4"],
        help="Supported formats: WAV, MP3, M4A, FLAC, OGG, AAC, MP4",
    )
    if uploaded_file is not None:
        st.session_state["audio_bytes"] = uploaded_file.read()
        st.session_state["audio_name"] = uploaded_file.name
        st.success(f"File locked in: {uploaded_file.name}")
        st.info(f"Size: {len(st.session_state['audio_bytes']) / 1024:.2f} KB")
        st.audio(st.session_state["audio_bytes"], format="audio/wav")
    else:
        st.info("Upload a file to unlock Prediction, Graph, and Result pages.")

    helper_cols = st.columns(2)
    with helper_cols[0]:
        st.markdown("Need sample data? Record ≥3 seconds of natural speech and save as WAV for peak fidelity.")
    with helper_cols[1]:
        if st.button("Reset Upload", key="reset_upload_btn"):
            st.session_state["audio_bytes"] = None
            st.session_state["audio_name"] = None
            st.success("Upload cleared. Ready for a fresh clip.")


def render_predict() -> None:
    render_section_header("Prediction Lab", "Launch detection", "ANALYZE")
    if st.session_state.get("audio_bytes") is None:
        st.warning("Upload audio before running the detector.")
        return

    st.write(f"Analyzing file: **{st.session_state.get('audio_name', 'audio.wav')}**")
    if st.button("🛡️ Detect Spoofing", key="detect_spoof_btn"):
        try:
            result = call_predict(
                st.session_state["audio_bytes"],
                st.session_state.get("audio_name", "audio.wav"),
            )
            spoof_p = float(result.get("spoof_probability", result.get("confidence", 0.5)))
            spoof_p = max(0.0, min(1.0, round(spoof_p, 3)))
            confidence = float(result.get("confidence", max(1.0 - spoof_p, spoof_p)))
            decision = result.get("prediction", "real")
            st.session_state["last_result"] = {
                "prediction": decision,
                "spoof_probability": spoof_p,
                "confidence": max(0.0, min(1.0, confidence)),
                "raw": result,
            }
            st.session_state["realtime_results"].append(
                {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "user_id": st.session_state.get("user_id", "unknown"),
                    "filename": st.session_state.get("audio_name", "audio.wav"),
                    "prediction": decision,
                    "confidence": round(confidence, 3),
                    "spoof_probability": spoof_p,
                    "api_backend": API_URL,
                }
            )
            st.success("Detection complete. Jump to Graph or Result for insights.")
        except Exception as exc:
            st.error(str(exc))


def render_graph() -> None:
    render_section_header("Intelligence Graphs", "Visualize probabilities and history", "VISUALS")
    last = st.session_state.get("last_result")
    if not last:
        st.info("Run a prediction to unlock graphs.")
        return

    decision = last.get("prediction", "real").lower()
    confidence = max(0.0, min(1.0, float(last.get("confidence", 0.5))))
    real_p = confidence if decision == "real" else 1.0 - confidence
    spoof_p = 1.0 - real_p

    tabs = st.tabs(["Probability Spectrum", "Session History"])
    with tabs[0]:
        fig = go.Figure(
            data=[go.Bar(x=["Real", "Spoof"], y=[real_p, spoof_p], marker_color=["#4CC9F0", "#FF5F7E"])],
        )
        fig.update_yaxes(range=[0, 1])
        st.plotly_chart(stylize_plot(fig), use_container_width=True)

    with tabs[1]:
        df = pd.DataFrame(st.session_state.get("realtime_results", []))
        if df.empty:
            st.info("No history yet. Run multiple predictions to populate trends.")
        else:
            history = go.Figure()
            history.add_trace(
                go.Scatter(
                    x=df["timestamp"],
                    y=df["spoof_probability"],
                    mode="lines+markers",
                    name="Spoof probability",
                    line=dict(color="#6C63FF"),
                )
            )
            st.plotly_chart(stylize_plot(history), use_container_width=True)
            st.dataframe(df, use_container_width=True, hide_index=True)


def render_result() -> None:
    render_section_header("Decision Room", "Downloadable verdicts and reasoning", "RESULT")
    result = st.session_state.get("last_result")
    if not result:
        st.info("Run a prediction first.")
        return

    decision = result.get("prediction", "real").upper()
    confidence = result.get("confidence", 0.5)
    spoof_p = result.get("spoof_probability", 0.5)
    real_p = 1 - spoof_p
    
    # Display user ID
    user_id = st.session_state.get("user_id", "Unknown")
    st.markdown(
        f"""
        <div style="background: rgba(76,201,240,0.15); border: 1px solid rgba(76,201,240,0.4); border-radius: 12px; padding: 1rem; margin-bottom: 1.5rem;">
            <p style="margin: 0; color: #4CC9F0; font-weight: 600;">
                👤 User ID: <span style="color: #fff;">{user_id}</span>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metrics = st.columns(3)
    metrics[0].metric("Decision", decision)
    metrics[1].metric("Confidence", f"{confidence*100:.1f}%")
    metrics[2].metric("Spoof Prob.", f"{spoof_p*100:.1f}%")

    cards = st.columns(2)
    with cards[0]:
        glass_card("Spoof Probability", f"{spoof_p*100:.2f}%", "⚠️", "Models agree on synthetic likelihood.")
    with cards[1]:
        glass_card("Authenticity", f"{real_p*100:.2f}%", "🛡️", "Confidence after hysteresis smoothing.")

    try:
        log_result_to_excel(
            {
                "filename": st.session_state.get("audio_name", "audio.wav"),
                "prediction": decision.lower(),
                "spoof_probability": spoof_p,
                "api_backend": API_URL,
                "confidence": confidence,
                "user_id": st.session_state.get("user_id", "unknown"),
            }
        )
    except Exception:
        pass

    df = pd.DataFrame(st.session_state.get("realtime_results", []))
    if not df.empty:
        # Format dataframe for display - convert decimals to percentages
        df_display = df.copy()
        
        # Format confidence and spoof_probability as percentages
        if "confidence" in df_display.columns:
            df_display["confidence"] = df_display["confidence"].apply(
                lambda x: f"{float(x) * 100:.2f}%" if pd.notna(x) and isinstance(x, (int, float)) else "N/A"
            )
        if "spoof_probability" in df_display.columns:
            df_display["spoof_probability"] = df_display["spoof_probability"].apply(
                lambda x: f"{float(x) * 100:.2f}%" if pd.notna(x) and isinstance(x, (int, float)) else "N/A"
            )
        
        # Capitalize prediction column
        if "prediction" in df_display.columns:
            df_display["prediction"] = df_display["prediction"].str.upper()
        
        # Rename columns for better display
        column_rename = {
            "timestamp": "Timestamp",
            "user_id": "User ID",
            "filename": "Filename",
            "prediction": "Prediction",
            "confidence": "Confidence",
            "spoof_probability": "Spoof Probability"
        }
        df_display = df_display.rename(columns=column_rename)
        
        # Generate separate PDF report for the latest prediction only
        try:
            # Get the latest result (most recent prediction)
            latest_result = st.session_state.get("realtime_results", [])
            if latest_result:
                latest_result = latest_result[-1]  # Get the last (most recent) prediction
                pdf_data = generate_single_prediction_pdf(
                    latest_result,
                    user_id=st.session_state.get("user_id", "Unknown")
                )
                # Create filename with timestamp and prediction
                filename_safe = latest_result.get("filename", "audio").replace(" ", "_").replace(".", "_")[:30]
                prediction_type = latest_result.get("prediction", "unknown").upper()
                timestamp_str = latest_result.get("timestamp", datetime.now().strftime('%Y%m%d_%H%M%S')).replace(":", "").replace("-", "").replace(" ", "_")
                st.download_button(
                    "📄 Download PDF Report (Latest Prediction)",
                    data=pdf_data,
                    file_name=f"voice_spoof_report_{prediction_type}_{timestamp_str}_{filename_safe}.pdf",
                    mime="application/pdf",
                )
        except Exception as e:
            st.error(f"Error generating PDF: {str(e)}")
            # Fallback to CSV if PDF generation fails
            st.download_button(
                "Download session log (CSV)",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="voice_spoof_session.csv",
                mime="text/csv",
            )
        st.dataframe(df_display, use_container_width=True, hide_index=True)

    st.code(
        f"{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} • "
        f"{st.session_state.get('audio_name','audio.wav')} • decision={decision} • confidence={confidence:.2f}",
        language="text",
    )


# Sidebar + routing ---------------------------------------------------------------
NAV_OPTIONS = {
    "Home": "🏠 Home",
    "Upload": "📤 Upload Audio",
    "Prediction": "🛡️ Prediction",
    "Graph": "📈 Graph",
    "Result": "✅ Result",
}


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <h2>NovaGuard</h2>
                <p>Voice spoofing shield</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        
        # Display user info if logged in
        if st.session_state.get("authenticated"):
            user_id = st.session_state.get("user_id", "Unknown")
            st.markdown(
                f"""
                <div style="background: rgba(76,201,240,0.15); border: 1px solid rgba(76,201,240,0.4); border-radius: 12px; padding: 0.75rem; margin-bottom: 1rem;">
                    <p style="margin: 0; color: #4CC9F0; font-size: 0.85rem; font-weight: 600;">
                        👤 User: <span style="color: #fff;">{user_id}</span>
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state["authenticated"] = False
                st.session_state["user_id"] = None
                st.session_state["nav_page"] = "Home"
                st.rerun()
            st.markdown("---")
        
        current_index = list(NAV_OPTIONS.keys()).index(st.session_state["nav_page"])
        page = st.radio(
            "Navigation",
            list(NAV_OPTIONS.keys()),
            format_func=lambda x: NAV_OPTIONS[x],
            index=current_index,
            label_visibility="collapsed",
        )
        st.markdown("---")
        st.caption(f"Backend: {API_URL}")
        st.markdown(
            "<div class='sidebar-cta'>Need deployment help? See <code>DEPLOYMENT_GUIDE.md</code></div>",
            unsafe_allow_html=True,
        )
    return page


def main() -> None:
    # Check authentication first
    if not st.session_state.get("authenticated", False):
        render_login()
        return
    
    # User is authenticated, show main app
    page = render_sidebar()
    st.session_state["nav_page"] = page

    if page == "Home":
        render_home()
    elif page == "Upload":
        render_upload()
    elif page == "Prediction":
        render_predict()
    elif page == "Graph":
        render_graph()
    elif page == "Result":
        render_result()


if __name__ == "__main__":
    main()

