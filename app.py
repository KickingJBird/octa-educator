"""
OCTA Educator Dashboard - Home Page
Interactive multimodal retinal imaging education platform
"""

import streamlit as st

st.set_page_config(
    page_title="OCTA Educator",
    page_icon="👁️",
    layout="wide"
)

# Header
st.title("👁️ Multimodal Retinal Imaging Educator")
st.subheader("Master OCT, OCTA, En Face, and Fundus Integration")

# Introduction
st.markdown("""
Welcome to the **Multimodal Retinal Imaging Educator** — your comprehensive platform for 
understanding how the same patient appears across four different imaging modalities.

This dashboard uses **real clinical images from public datasets** with proper citations, 
teaching you to recognize patterns across OCT B-scans, OCTA flow maps, En Face projections, 
and fundus photography.
""")

st.markdown("---")

# Key Features
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🔬 Real Dataset Images")
    st.write("""
    - Kermany OCT Dataset (84,000+ images)
    - OCTA-500 (500 patients)
    - IDRiD Fundus (516 images)
    - All properly cited
    """)

with col2:
    st.markdown("### 📊 Disease Coverage")
    st.write("""
    - **Macular:** DME, DR, AMD, CNV, CSC, ERM
    - **Optic Nerve:** Glaucoma, NAION
    - **Severity levels** for each
    - Normal comparisons
    """)

with col3:
    st.markdown("### 🎯 Learning Modules")
    st.write("""
    - Four Modalities Comparison
    - Two-Modality Decisions
    - En Face Mastery
    - OCTA Fundamentals
    - Artifact Recognition
    """)

st.markdown("---")

# Problem Statement
st.header("🎯 The Problem This Solves")

st.info("""
**Only ~20% of clinicians effectively use En Face and OCTA** despite having these capabilities 
on modern OCT devices like the Topcon Maestro2 and Triton.

**Why?** They don't know:
- When to use each modality
- What patterns to look for
- How findings integrate across modalities
- Which clinical decisions each modality guides

**This dashboard solves that.**
""")

st.markdown("---")

# The Learning Approach
st.header("📚 How This Works")

st.markdown("""
### Progressive Learning Path:

**1. Start with Four Modalities Comparison** 👉
   - See the SAME patient in all 4 views
   - Learn what each modality reveals
   - Understand why you need all 4

**2. Focus on Two-Modality Decisions** 👉
   - Real clinical scenarios
   - See how 2 modalities guide treatment
   - OCT + OCTA, OCT + En Face, etc.

**3. Master En Face Imaging** 👉
   - Layer selection guide
   - When to use which slab
   - The most underutilized feature!

**4. Practice with OCTA Fundamentals** 👉
   - FAZ measurement
   - Vessel density concepts
   - Ischemia detection

**5. Test Your Knowledge** 👉
   - Artifact recognition quiz
   - Clinical decision challenges
   - Track your progress
""")

st.markdown("---")

# Navigation Guide
st.header("🧭 Navigation Guide")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 📖 Educational Pages
    
    - **Four Modalities:** Complete disease comparisons
    - **Two-Modality Decisions:** Clinical decision-making
    - **En Face Mastery:** Layer selection guide
    - **OCTA Fundamentals:** Flow imaging concepts
    - **Artifact Quiz:** Test your recognition skills
    - **Clinical Decisions:** Disease-specific workflows
    """)

with col2:
    st.markdown("""
    ### 💡 Tips for Best Learning
    
    1. **Start with familiar pathology** (DME, AMD)
    2. **Compare severity levels** side-by-side
    3. **Focus on one modality** then integrate
    4. **Take the quiz** to test knowledge
    5. **Return regularly** as images are added
    6. **Use at work** alongside real cases
    """)

st.markdown("---")

# Dataset Information
st.header("📁 Data Sources")

st.success("""
**All images from publicly available datasets with proper academic citations:**

- **OCT B-scans:** Kermany et al. (2018) - 84,484 images, CC-BY 4.0 license
- **OCTA:** OCTA-500 dataset - Li et al. (2024), IEEE DataPort
- **Fundus Photography:** IDRiD dataset - Porwal et al. (2018), CC-BY 4.0
- **En Face:** Generated from volumetric OCT data

Every image includes citation and license information. No patient identifiable information included.
""")

st.markdown("---")

# Clinical Relevance
st.header("🏥 Clinical Relevance")

st.markdown("""
### Real-World Impact:

**For DME Patients:**
- OCT shows edema severity → guides treatment intensity
- OCTA shows ischemia extent → predicts response to anti-VEGF
- **Missing OCTA = missing 30-40% of cases with poor prognosis**

**For AMD Patients:**
- OCT shows fluid → confirms wet AMD
- OCTA shows CNV flow → distinguishes from CSC
- **Prevents misdiagnosis and inappropriate treatment**

**For Glaucoma Patients:**
- OCT shows RNFL thickness → quantifies damage
- OCTA shows vessel density → detects early changes
- **Vessel loss may precede structural thinning**

**For All Patients:**
- En Face shows GEOGRAPHIC EXTENT → not just one line
- **Most underused modality with huge clinical value**
""")

st.markdown("---")

# Getting Started
st.header("🚀 Ready to Start?")

st.info("""
👈 **Use the sidebar** to navigate through modules.

We recommend starting with **"Four Modalities Comparison"** to see how the same 
patient appears across all imaging types. Then move to **"Two-Modality Decisions"** 
for focused clinical scenarios.

All images load directly from public datasets — no downloads required!
""")

# Footer
st.markdown("---")
st.caption("""
**OCTA Educator Dashboard** | Built for optometrists and ophthalmologists  
Data sources: Kermany et al., OCTA-500, IDRiD, and other public datasets  
All images used under academic/educational licenses with proper attribution  
Version 1.0 | January 2026
""")
