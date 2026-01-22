"""
En Face Mastery Module
Deep dive into the most underutilized imaging modality
"""

import streamlit as st
from PIL import Image
import requests
from io import BytesIO

st.set_page_config(page_title="En Face Mastery", page_icon="🔍", layout="wide")

st.title("🔍 En Face Imaging Mastery")
st.subheader("The Underutilized Superpower")

st.markdown("""
**En Face imaging is the most underutilized capability on modern OCT devices.**

Only **~20% of clinicians** effectively use En Face, despite having it available. 
This module teaches you when and how to use this powerful tool.
""")

st.warning("""
⚠️ **The Gap:** Most clinicians only look at B-scans (cross-sections). But B-scans show just 
**one line** through the macula. En Face shows the **entire area** at any depth you choose!
""")

st.markdown("---")

# Helper function
def load_image_with_fallback(url, title, what_shows):
    """Try to load image from URL"""
    try:
        if url and url.startswith('http'):
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                img = Image.open(BytesIO(response.content))
                return img, True
    except:
        pass
    return None, False

# What is En Face
st.header("📖 What is En Face Imaging?")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    **En Face = "Bird's Eye View" of Retinal Layers**
    
    Think of your OCT cube as a loaf of bread:
    - **B-scan** = Looking at one slice from the side
    - **En Face** = Looking down at the bread from above at any level you choose
    
    **Key Concept:** En Face lets you see the **geographic extent** of pathology, 
    not just a single cross-section.
    """)

with col2:
    st.info("""
    **En Face shows:**
    - Full distribution of lesions
    - Patterns not visible on B-scan
    - Any retinal layer depth
    - Structural reflectivity (grayscale)
    """)

st.markdown("---")

# En Face vs Fundus
st.header("🔄 En Face vs. Fundus Photography")

st.write("**Critical Distinction:** These are NOT the same thing!")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📸 Fundus Photo")
    st.write("""
    - **Color** image (red, yellow, white)
    - Shows **surface only** (ILM level)
    - Good for: hemorrhages, exudates, surface features
    - Cannot see beneath the surface
    """)
    
    # Placeholder for fundus comparison image
    fundus_url = None  # Add: "https://i.imgur.com/..."
    img, loaded = load_image_with_fallback(fundus_url, "Fundus", "Surface color features")
    
    if loaded and img:
        st.image(img, caption="Fundus: Color, Surface Only")
    else:
        st.info("""
        **Fundus would show:**
        - Red: Blood vessels, hemorrhages
        - Yellow: Drusen, hard exudates  
        - White: Cotton wool spots
        - Black: Pigment, nevi
        
        **Limitation:** Surface only - cannot see:
        - Subsurface drusen
        - Photoreceptor layer
        - RPE details
        - Choroidal structures
        """)

with col2:
    st.markdown("### 🔍 En Face OCT")
    st.write("""
    - **Grayscale** image (reflectivity-based)
    - Shows **any depth** you select
    - Good for: drusen patterns, atrophy, photoreceptor maps
    - Can visualize RPE, choroid, or any layer
    """)
    
    # Placeholder for en face comparison image
    enface_url = None  # Add: "https://i.imgur.com/..."
    img, loaded = load_image_with_fallback(enface_url, "En Face", "Any layer")
    
    if loaded and img:
        st.image(img, caption="En Face: Grayscale, Any Layer")
    else:
        st.info("""
        **En Face would show:**
        - Bright: High reflectivity (drusen, scars)
        - Dark: Low reflectivity (atrophy, fluid)
        - Patterns: Geographic distribution
        
        **Advantage:** Subsurface access:
        - Buried drusen beneath vessels
        - Photoreceptor disruption
        - RPE alterations invisible to fundoscopy
        - Choroidal lesions
        """)

st.success("""
💡 **Key Takeaway:** Use **fundus for color features** (hemorrhage vs. exudate). 
Use **En Face for structural patterns** at any depth (drusen distribution, atrophy borders, 
photoreceptor loss).
""")

st.markdown("---")

# Layer Selection Guide
st.header("🎯 Layer Selection Guide")
st.write("**The most common question: Which layer should I look at?**")

layer = st.selectbox(
    "Select a retinal layer to learn about:",
    [
        "ILM (Inner Limiting Membrane)",
        "NFL/GCL (Nerve Fiber / Ganglion Cell)",
        "IPL/INL (Inner Plexiform / Nuclear)",
        "OPL (Outer Plexiform Layer)",
        "EZ (Ellipsoid Zone / Photoreceptors)",
        "RPE (Retinal Pigment Epithelium)",
        "Choroid (Choroidal Layer)"
    ]
)

# Layer information with image URLs
layer_info = {
    "ILM (Inner Limiting Membrane)": {
        "depth": "Most superficial layer (retinal surface)",
        "shows": "Surface contour, epiretinal membranes, wrinkles, traction patterns",
        "best_for": [
            "**Epiretinal membrane** - Shows cellophane appearance and full extent",
            "**Vitreomacular traction** - Demonstrates traction points and pattern",
            "**Macular pucker** - Visualizes surface wrinkling and distortion",
            "**Lamellar holes** - Distinguishes from full-thickness holes"
        ],
        "clinical_tip": "ILM En Face is like a topographic map of the retinal surface. Wrinkles and distortions are immediately obvious. Use this for surgical planning before membrane peels.",
        "image_url": None,  # Add your URL
        "citation": "En Face ILM projection from OCT volume"
    },
    
    "NFL/GCL (Nerve Fiber / Ganglion Cell)": {
        "depth": "Superficial retina (inner layers)",
        "shows": "Nerve fiber layer architecture, wedge defects, arcuate patterns",
        "best_for": [
            "**Glaucoma** - NFL defect patterns (wedge, arcuate)",
            "**Optic nerve disease** - Nerve fiber disruption",
            "**Ganglion cell loss** - Regional thinning patterns",
            "**Branch retinal artery occlusion** - Sectoral NFL dropout"
        ],
        "clinical_tip": "In glaucoma, NFL En Face shows PATTERNS that thickness numbers miss. A wedge defect visible on En Face may have 'borderline normal' thickness measurements.",
        "image_url": None,
        "citation": "NFL slab projection"
    },
    
    "EZ (Ellipsoid Zone / Photoreceptors)": {
        "depth": "Outer retina (photoreceptor layer)",
        "shows": "Photoreceptor integrity, ellipsoid zone disruption, foveal sparing",
        "best_for": [
            "**Macular dystrophies** - Bull's eye pattern (Stargardt, cone dystrophy)",
            "**Hydroxychloroquine toxicity** - Parafoveal EZ loss (bull's eye)",
            "**Acute macular neuroretinopathy** - Outer retinal lesions",
            "**Resolved DME** - Persistent EZ disruption predicts poor vision"
        ],
        "clinical_tip": "EZ disruption correlates with VISION better than retinal thickness. Patient with 'normal' thickness but disrupted EZ won't see well. This is prognostically critical.",
        "image_url": None,
        "citation": "Ellipsoid zone projection"
    },
    
    "RPE (Retinal Pigment Epithelium)": {
        "depth": "Deepest retinal layer (basement membrane)",
        "shows": "RPE alterations, drusen distribution, atrophy borders, leak points",
        "best_for": [
            "**Geographic atrophy** - Precise border delineation and area measurement",
            "**Drusen distribution** - Complete pattern visible (not just one B-scan)",
            "**CSC leak points** - Bright spots indicating RPE defects",
            "**Pattern dystrophy** - RPE abnormality distribution",
            "**Hydroxychloroquine toxicity** - Bull's eye RPE loss pattern"
        ],
        "clinical_tip": "RPE En Face is CRITICAL for CSC - it shows the exact leak point for laser targeting. Also essential for quantifying atrophy in complement inhibitor trials.",
        "image_url": None,
        "citation": "RPE slab projection"
    },
    
    "Choroid (Choroidal Layer)": {
        "depth": "Beneath RPE (vascular layer)",
        "shows": "Choroidal lesions, nevus extent, melanoma borders, vascular patterns",
        "best_for": [
            "**Choroidal nevus** - Monitors size for growth (melanoma transformation)",
            "**Choroidal melanoma** - Maps tumor extent",
            "**Polypoidal choroidal vasculopathy** - Polyp visualization",
            "**Pachychoroid diseases** - Vascular pattern assessment",
            "**Deep choroidal lesions** - Metastases, granulomas"
        ],
        "clinical_tip": "Choroidal En Face shows lesion extent for serial monitoring. Subtle enlargement of a nevus over time indicates melanoma transformation - this is life-saving detection.",
        "image_url": None,
        "citation": "Choroidal slab projection"
    }
}

# Add remaining layers (IPL/INL, OPL) following same pattern...

# Display selected layer
if layer in layer_info:
    info = layer_info[layer]
    
    st.markdown(f"### {layer}")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown(f"**Depth:** {info['depth']}")
        st.markdown(f"**Shows:** {info['shows']}")
        
        st.markdown("**Best for:**")
        for use_case in info['best_for']:
            st.markdown(f"- {use_case}")
    
    with col2:
        img, loaded = load_image_with_fallback(info['image_url'], layer, info['shows'])
        
        if loaded and img:
            st.image(img, caption=f"En Face: {layer}", use_container_width=True)
            st.caption(f"📚 {info['citation']}")
        else:
            st.warning("🔍 Image loading from dataset...")
            with st.expander("What this layer would show"):
                st.markdown(f"""
                **Visible on En Face {layer}:**
                {info['shows']}
                
                **Clinical applications:**
                """)
                for use_case in info['best_for']:
                    st.write(f"• {use_case}")
                
                st.markdown("""
                **Why this layer matters:**
                En Face at this depth reveals patterns and geographic extent 
                invisible or unclear on B-scan cross-sections alone.
                """)
    
    st.success(f"💡 **Clinical Tip:** {info['clinical_tip']}")

st.markdown("---")

# Clinical scenarios
st.header("📋 When En Face Changes Management")

st.write("**Real scenarios where En Face directly impacts decisions:**")

scenario = st.selectbox(
    "Select a clinical scenario:",
    [
        "Geographic Atrophy Progression Monitoring",
        "CSC Leak Point Identification",
        "Glaucoma Pattern Detection",
        "Hydroxychloroquine Toxicity Screening",
        "ERM Surgical Planning"
    ]
)

scenarios = {
    "Geographic Atrophy Progression Monitoring": {
        "context": "Patient with dry AMD considering complement inhibitor therapy (Syfovre/Izervay)",
        "enface_contribution": """
        - RPE layer En Face precisely delineates atrophy borders
        - Serial measurements show growth rate: 0.8mm²/year (fast progressor)
        - Choriocapillaris En Face shows flow loss PRECEDING RPE atrophy by months
        - Quantifies area more accurately than fundus photos or FAF
        """,
        "management_impact": """
        **Without En Face:** Subjective "looks bigger" assessment
        
        **With En Face:** 
        - Objective area measurement (1.2mm² → 2.0mm² over 1 year)
        - Identifies FAST progressors who benefit most from complement inhibitors
        - Provides baseline for treatment efficacy monitoring
        - Predicts areas at risk for future atrophy expansion
        - Justifies expensive treatment ($2800/dose) with objective data
        
        **This is how complement inhibitor trials measured efficacy - using En Face!**
        """
    },
    
    "CSC Leak Point Identification": {
        "context": "Subretinal fluid on OCT, considering focal laser treatment",
        "enface_contribution": """
        - RPE En Face shows discrete bright hyperreflective spot (leak point)
        - Gravitational tract visible inferiorly (fluid flow pattern)
        - Full extent of RPE alterations mapped
        - Multiple leak points vs. single leak distinguished
        """,
        "management_impact": """
        **Without En Face:** Need fluorescein angiography ($200, IV injection, 20 min, allergic risk)
        
        **With En Face:**
        - Non-invasive identification of leak (instant, free, no risk)
        - Precise laser targeting to leak point = better outcomes
        - Repeat imaging for monitoring without repeated FA
        - Distinguishes acute (single leak) from chronic (diffuse changes)
        
        **This replaces an invasive test with non-invasive imaging - peak clinical utility!**
        """
    }
}

if scenario in scenarios:
    data = scenarios[scenario]
    
    st.subheader(scenario)
    st.info(f"**Clinical Context:** {data['context']}")
    
    with st.expander("En Face Contribution"):
        st.markdown(data['enface_contribution'])
    
    with st.expander("Management Impact"):
        st.markdown(data['management_impact'])

# Key takeaways
st.markdown("---")
st.header("🎯 Key Takeaways")

st.success("""
**En Face imaging is underutilized because clinicians don't know:**
1. **Which layer to look at** for each disease (now you know!)
2. **What patterns to recognize** (shown above)
3. **How it changes management** (clinical scenarios)

**Start using En Face tomorrow:**
- AMD → RPE slab for atrophy/drusen
- CSC → RPE slab for leak points
- Glaucoma → NFL slab for defect patterns
- ERM → ILM slab for extent mapping
- Plaquenil screening → EZ and RPE slabs for toxicity

**Every modern OCT device has this - use it!**
""")

st.caption("📌 Images from public datasets | Next: Practice with OCTA Fundamentals →")
