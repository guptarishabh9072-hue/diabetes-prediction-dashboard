"""Reusable UI components for the dashboard."""

import streamlit as st

from src.ui.styles import inject_custom_css


def apply_theme():
    """Apply global Datamint theme."""
    st.markdown(inject_custom_css(), unsafe_allow_html=True)


def render_hero(title: str, subtitle: str, badge: str = "Datamint AI"):
    """Render branded hero banner."""
    st.markdown(
        f"""
        <div class="dm-hero">
            <div class="dm-badge">{badge}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(title: str, value: str, subtitle: str = ""):
    """Render a styled KPI card."""
    sub_html = f'<div class="dm-card-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f"""
        <div class="dm-card">
            <div class="dm-card-title">{title}</div>
            <div class="dm-card-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_risk_gauge(risk_pct: float, pill_class: str, risk_label: str):
    """Render circular risk gauge with color ring."""
    color = "#2ecc71" if risk_pct < 40 else ("#f1c40f" if risk_pct < 70 else "#e74c3c")
    st.markdown(
        f"""
        <div class="dm-gauge-wrap">
            <div class="dm-gauge-ring" style="background: conic-gradient({color} {risk_pct * 3.6}deg, #1e293b 0deg);">
                <div class="dm-gauge-inner">
                    <div class="dm-gauge-pct" style="color:{color}">{risk_pct:.1f}%</div>
                    <div class="dm-gauge-label">Diabetes Risk</div>
                </div>
            </div>
            <span class="dm-pill {pill_class}">{risk_label}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_tip(text: str):
    """Render a styled tip box."""
    st.markdown(f'<div class="dm-tip">{text}</div>', unsafe_allow_html=True)


def render_footer():
    """Render page footer."""
    st.markdown(
        """
        <div class="dm-footer">
            Diabetes Prediction Dashboard &nbsp;|&nbsp;
            Built by <strong>Datamint</strong> &nbsp;|&nbsp;
            MIT License &nbsp;|&nbsp;
            For educational purposes only — not medical advice.
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_branding(metrics):
    """Render sidebar logo and quick stats."""
    st.sidebar.markdown("## 🩺 Datamint")
    st.sidebar.markdown("*Diabetes Prediction AI*")
    st.sidebar.markdown("---")

    if metrics:
        acc = metrics.get("evaluation", {}).get("accuracy", metrics.get("training_accuracy_on_test_split", 0))
        st.sidebar.markdown("**Live Model Stats**")
        st.sidebar.metric("Model", metrics.get("best_model", "—"))
        st.sidebar.metric("Accuracy", f"{acc * 100:.1f}%")
        if "evaluation" in metrics:
            st.sidebar.metric("ROC-AUC", f"{metrics['evaluation']['roc_auc']:.3f}")
        st.sidebar.markdown("---")
