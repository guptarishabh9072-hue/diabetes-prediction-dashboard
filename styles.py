"""Custom CSS theme for the Datamint Diabetes Dashboard."""


def inject_custom_css():
    """Inject Datamint-branded styles into the Streamlit app."""
    return """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        /* Hide default Streamlit header/footer clutter */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        /* Hero banner */
        .dm-hero {
            background: linear-gradient(135deg, #0a1628 0%, #132238 50%, #0d4f4f 100%);
            border: 1px solid rgba(0, 212, 170, 0.25);
            border-radius: 20px;
            padding: 2rem 2.5rem;
            margin-bottom: 1.5rem;
            position: relative;
            overflow: hidden;
        }
        .dm-hero::before {
            content: '';
            position: absolute;
            top: -50%;
            right: -10%;
            width: 300px;
            height: 300px;
            background: radial-gradient(circle, rgba(0,212,170,0.15) 0%, transparent 70%);
            border-radius: 50%;
        }
        .dm-hero h1 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 2.2rem;
            font-weight: 700;
            color: #ffffff;
            margin: 0 0 0.5rem 0;
        }
        .dm-hero p {
            color: #94a3b8;
            font-size: 1.05rem;
            margin: 0;
        }
        .dm-badge {
            display: inline-block;
            background: rgba(0, 212, 170, 0.15);
            color: #00d4aa;
            border: 1px solid rgba(0, 212, 170, 0.4);
            border-radius: 999px;
            padding: 0.25rem 0.85rem;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            margin-bottom: 0.75rem;
        }

        /* Glass cards */
        .dm-card {
            background: rgba(19, 34, 56, 0.85);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1rem;
            backdrop-filter: blur(10px);
        }
        .dm-card-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-bottom: 0.35rem;
        }
        .dm-card-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: #ffffff;
        }
        .dm-card-sub {
            font-size: 0.82rem;
            color: #64748b;
            margin-top: 0.2rem;
        }

        /* Risk gauge */
        .dm-gauge-wrap {
            text-align: center;
            padding: 1rem 0;
        }
        .dm-gauge-ring {
            width: 180px;
            height: 180px;
            border-radius: 50%;
            margin: 0 auto 1rem;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
        }
        .dm-gauge-inner {
            width: 140px;
            height: 140px;
            border-radius: 50%;
            background: #132238;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border: 2px solid rgba(255,255,255,0.06);
        }
        .dm-gauge-pct {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 2.4rem;
            font-weight: 700;
            line-height: 1;
        }
        .dm-gauge-label {
            font-size: 0.75rem;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 0.25rem;
        }

        /* Risk level pills */
        .dm-pill {
            display: inline-block;
            padding: 0.4rem 1rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.9rem;
        }
        .dm-pill-low { background: rgba(46, 204, 113, 0.2); color: #2ecc71; border: 1px solid #2ecc71; }
        .dm-pill-mod { background: rgba(241, 196, 15, 0.2); color: #f1c40f; border: 1px solid #f1c40f; }
        .dm-pill-high { background: rgba(231, 76, 60, 0.2); color: #e74c3c; border: 1px solid #e74c3c; }

        /* Nav cards on home */
        .dm-nav-card {
            background: linear-gradient(145deg, #132238, #0f1a2e);
            border: 1px solid rgba(0, 212, 170, 0.15);
            border-radius: 14px;
            padding: 1.25rem;
            height: 100%;
            transition: border-color 0.2s;
        }
        .dm-nav-card:hover {
            border-color: rgba(0, 212, 170, 0.5);
        }
        .dm-nav-icon { font-size: 1.8rem; margin-bottom: 0.5rem; }
        .dm-nav-title {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            color: #fff;
            font-size: 1rem;
        }
        .dm-nav-desc { color: #64748b; font-size: 0.85rem; margin-top: 0.3rem; }

        /* Sidebar branding */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0a1628 0%, #0d2137 100%);
            border-right: 1px solid rgba(0, 212, 170, 0.12);
        }
        [data-testid="stSidebar"] .stRadio label {
            font-weight: 500;
        }

        /* Tip boxes */
        .dm-tip {
            background: rgba(0, 212, 170, 0.08);
            border-left: 3px solid #00d4aa;
            border-radius: 0 10px 10px 0;
            padding: 0.85rem 1rem;
            margin: 0.5rem 0;
            color: #cbd5e1;
            font-size: 0.9rem;
        }

        /* Footer */
        .dm-footer {
            text-align: center;
            color: #475569;
            font-size: 0.78rem;
            padding: 1.5rem 0 0.5rem;
            border-top: 1px solid rgba(255,255,255,0.06);
            margin-top: 2rem;
        }
    </style>
    """
