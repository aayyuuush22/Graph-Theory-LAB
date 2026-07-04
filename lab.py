import streamlit as st
import os
from pathlib import Path
import streamlit.components.v1 as components

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Graph Theory and Combinatorics Laboratory",
    page_icon="📘",
    layout="wide"
)

# ==========================================================
# PATHS
# ==========================================================

BASE_DIR = Path(__file__).parent

THEORY_DIR = BASE_DIR / "theory"

DOC_DIR = BASE_DIR / "DOCUMENTS"

NETWORKX_DIR = BASE_DIR / "CODES" / "networkx"

WITHOUT_DIR = BASE_DIR / "CODES" / "without_networkx"

PSEUDO_DIR = BASE_DIR / "CODES" / "Pseudo Code"

OUTPUT_NX = BASE_DIR / "OUTPUTS" / "networkx"

OUTPUT_WNX = BASE_DIR / "OUTPUTS" / "without_networkx"

OUTPUT_PSEUDO = BASE_DIR / "OUTPUTS" / "pseudocode"

LOGO = BASE_DIR / "assets" / "graph_home.png"

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.block-container{
    padding-top:0rem;
}

header{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

.main{
    background-color:#ffffff;
}

.exp-title{
    font-size:26px;
    font-weight:bold;
    color:#0f172a;
}

.footer{
    text-align:center;
    padding:15px;
    margin-top:50px;
    border-top:1px solid #ddd;
    font-size:16px;
    font-weight:bold;
}

.code-box{
    border-radius:10px;
}
    
html, body, [data-testid="stAppViewContainer"]{
height:100%;
}

.main .block-container{
min-height:85vh;
display:flex;
flex-direction:column;
}

.footer{
margin-top:auto;
text-align:center;
padding:15px;
font-weight:bold;
border-top:1px solid #ccc;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

col1, col2 = st.columns([1, 5])

with col1:
    if LOGO.exists():
        st.image(str(LOGO), width=110)

with col2:
    st.markdown("""
    <h1 style='margin-bottom:0px;'>
    Graph Theory and Combinetrics
    </h1>

    <h3 style='color:#0f766e;margin-top:0px;'>
    NetworkX Graph Theory Virtual Laboratory
    </h3>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.title("📘 Experiments")

experiment = st.sidebar.radio(
    "Select Experiment",
    [f"Experiment {i}" for i in range(1, 12)]
)

exp_no = int(experiment.split()[-1])

st.sidebar.markdown("---")

# ==========================================================
# FILE LOCATIONS
# ==========================================================

theory_file = THEORY_DIR / f"exp{exp_no}.md"

networkx_file = NETWORKX_DIR / f"exp{exp_no}.py"

without_file = WITHOUT_DIR / f"exp{exp_no}a.py"

pseudo_file = PSEUDO_DIR / f"exp{exp_no}b.py"

doc_file = DOC_DIR / f"Experiment No. {exp_no:02d}.docx"

output_nx = OUTPUT_NX / f"output{exp_no}.png"

output_wnx = OUTPUT_WNX / f"output{exp_no}.png"

output_pseudo = OUTPUT_PSEUDO / f"output{exp_no}.png"

# ==========================================================
# TITLE
# ==========================================================

st.markdown(
    f"<div class='exp-title'>Experiment {exp_no}</div>",
    unsafe_allow_html=True
)

st.write("")

# ==========================================================
# TABS
# ==========================================================

tabs = st.tabs([
    "📖 Theory",
    "🌐 NetworkX Code",
    "🧮 Without NetworkX",
    "📝 Pseudo Code",
    "🖼 Output",
    "📄 Document"
])

# ==========================================================
# THEORY
# ==========================================================

with tabs[0]:

    if theory_file.exists():

        with open(theory_file, "r", encoding="utf-8") as f:
            st.markdown(f.read())

    else:
        st.warning("Theory file not found")

# ==========================================================
# NETWORKX
# ==========================================================

with tabs[1]:

    if networkx_file.exists():

        code = networkx_file.read_text(encoding="utf-8")

        st.code(code, language="python")

    else:
        st.warning("NetworkX code not available")

# ==========================================================
# WITHOUT NETWORKX
# ==========================================================

with tabs[2]:

    if without_file.exists():

        code = without_file.read_text(encoding="utf-8")

        st.code(code, language="python")

    else:
        st.warning("Without NetworkX code not available")

# ==========================================================
# PSEUDOCODE
# ==========================================================

with tabs[3]:

    if pseudo_file.exists():

        code = pseudo_file.read_text(encoding="utf-8")

        st.code(code, language="python")

    else:
        st.info("Pseudo Code not available")

# ==========================================================
# OUTPUTS
# ==========================================================

with tabs[4]:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("NetworkX")

        if output_nx.exists():
            st.image(str(output_nx), use_container_width=True)

    with col2:
        st.subheader("Without NetworkX")

        if output_wnx.exists():
            st.image(str(output_wnx), use_container_width=True)

    with col3:
        st.subheader("Pseudo Code")

        if output_pseudo.exists():
            st.image(str(output_pseudo), use_container_width=True)

# ==========================================================
# DOCUMENT
# ==========================================================

with tabs[5]:

    if doc_file.exists():

        with open(doc_file, "rb") as f:

            data = f.read()

        st.download_button(
            "📄 Open Document",
            data=data,
            file_name=doc_file.name,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

        st.info(
            "Click the button above to open the experiment document."
        )

    else:
        st.warning("Document not found")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
"""
<div class='footer'>
Ayush Sharma | 24B-CO-011 | Semester-4
</div>
""",
unsafe_allow_html=True
)