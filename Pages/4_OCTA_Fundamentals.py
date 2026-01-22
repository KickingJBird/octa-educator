"""
OCTA Fundamentals Module
Core concepts for optical coherence tomography angiography
"""

import streamlit as st
from PIL import Image
import requests
from io import BytesIO

st.set_page_config(page_title="OCTA Fundamentals", page_icon="🩸", layout="wide")

st.title("🩸 OCTA Fundamentals")
st.subheader("Blood Flow Imaging Without Injection")

st.markdown("""
**OCTA = Optical Coherence Tomography Angiography**

The revolutionary capability to see **blood flow** without any dye injection. 
This module teaches core OCTA concepts and clinical applications.
""")

st.info("""
**Why OCTA matters:**
- No injection needed (no allergic reactions, no wait time)
- Repeatable frequently (monitor treatment response)
- Depth-resolved (separates superficial from deep plexus)
- Quantitative (vessel density, FAZ area measurements)
""")

st.markdown("---")

# Helper function
def load_image_with_fallback(url, title, what_shows):
    """Try to load image"""
    try:
        if url and url.startswith('http'):
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                img = Image.open(BytesIO(response.content))
                return img, True
    except:
        pass
    return None, False

# How OCTA Works
st.header("🔬 How OCTA Works")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    **Motion Contrast Detection:**
    
    1. OCT scans same location repeatedly (typically 2-4 times)
    2. Static tissue = same signal each time
    3. Moving blood = different signal (decorrelation)
    4. Algorithm isolates the decorrelation = blood flow map
    
    **Key advantage:** Only moving blood creates signal. 
    No dye needed - intrinsic contrast!
    """)

with col2:
    st.info("""
    **What OCTA sees:**
    - ✅ Capillaries >10μm
    - ✅ Arterioles and venules
    - ✅ Neovascularization
    - ❌ Very slow flow (<3mm/s)
    - ❌ Individual RBCs
    """)

st.markdown("---")

# Vascular Layers
st.header("🗺️ Retinal Vascular Layers")

st.write("**OCTA segments retinal vasculature into distinct layers:**")

layer_select = st.selectbox(
    "Select a vascular layer:",
    [
        "Superficial Capillary Plexus (SCP)",
        "Deep Capillary Plexus (DCP)",
        "Outer Retina / Avascular",
        "Choriocapillaris (CC)",
        "Radial Peripapillary Capillaries (RPC)"
    ]
)

vascular_layers = {
    "Superficial Capillary Plexus (SCP)": {
        "location": "NFL/GCL - Inner plexiform layer",
        "supplies": "Inner retina (NFL, GCL, IPL)",
        "shows": "Large vessel arcade, capillary network, FAZ",
        "best_for": [
            "**Diabetic retinopathy** - Microaneurysms most visible here",
            "**Retinal vein occlusion** - Nonperfusion areas, collaterals",
            "**Radiation retinopathy** - Telangiectasias",
            "**CNV Type 2** - Above RPE neovascular networks",
            "**Normal FAZ measurement** - Most consistent layer for FAZ"
        ],
        "normal_values": "Vessel density 45-55%, FAZ area 0.2-0.4 mm²",
        "clinical_tip": "SCP is usually LESS affected than DCP in early DR. If SCP shows severe dropout, disease is advanced.",
        "image_url": None,
        "citation": "OCTA-500 Dataset - SCP normal"
    },
    
    "Deep Capillary Plexus (DCP)": {
        "location": "INL - OPL (inner nuclear to outer plexiform)",
        "supplies": "Outer inner retina (bipolar cells, horizontal cells)",
        "shows": "Dense capillary meshwork, FAZ (larger than SCP)",
        "best_for": [
            "**Early diabetic retinopathy** - DCP affected FIRST!",
            "**Diabetic macular edema** - Correlates with cystoid changes",
            "**Macular ischemia** - DCP dropout predicts vision loss",
            "**Paracentral acute middle maculopathy (PAMM)** - Characteristic DCP loss",
            "**Retinal vein occlusion** - Early ischemic changes"
        ],
        "normal_values": "Vessel density 50-60%, FAZ area 0.3-0.5 mm² (larger than SCP)",
        "clinical_tip": "DCP changes appear BEFORE fundus findings in DR. This is OCTA's predictive power!",
        "image_url": None,
        "citation": "OCTA-500 Dataset - DCP normal"
    },
    
    "Outer Retina / Avascular": {
        "location": "ONL - RPE (outer nuclear layer to RPE)",
        "supplies": "Photoreceptors (via choriocapillaris from below)",
        "shows": "Normally NO vessels (dark) - any flow is pathologic",
        "best_for": [
            "**CNV Type 2** - Neovascularization ABOVE RPE (classic CNV)",
            "**Retinal angiomatous proliferation (RAP)** - Intraretinal neovascularization",
            "**Macular dystrophies** - Should be completely avascular",
            "**Detecting abnormal neovascularization** - Any flow here is abnormal!"
        ],
        "normal_values": "NO flow signal (should be completely dark)",
        "clinical_tip": "This layer is NORMALLY avascular. ANY flow signal = neovascularization. Super sensitive for detecting CNV!",
        "image_url": None,
        "citation": "Outer retina slab - avascular zone"
    },
    
    "Choriocapillaris (CC)": {
        "location": "Between RPE and Bruch's membrane",
        "supplies": "Outer retina and RPE from choroidal circulation",
        "shows": "Dense capillary network, flow deficits",
        "best_for": [
            "**CNV Type 1** - Sub-RPE neovascular networks (occult CNV)",
            "**Geographic atrophy** - CC loss PRECEDES RPE atrophy",
            "**Polypoidal choroidal vasculopathy** - Polyp identification",
            "**Central serous chorioretinopathy** - Reduced flow areas",
            "**AMD monitoring** - Flow voids predict atrophy expansion"
        ],
        "normal_values": "Dense meshwork, flow deficits <10% area",
        "clinical_tip": "CC flow loss appears MONTHS before RPE atrophy in AMD. This predicts where atrophy will expand!",
        "image_url": None,
        "citation": "OCTA-500 Dataset - Choriocapillaris"
    },
    
    "Radial Peripapillary Capillaries (RPC)": {
        "location": "Around optic nerve head (peripapillary RNFL)",
        "supplies": "Nerve fiber layer around disc",
        "shows": "Radial capillary pattern around nerve",
        "best_for": [
            "**Glaucoma** - Vessel density reduction",
            "**Optic nerve diseases** - Ischemia detection",
            "**Anterior ischemic optic neuropathy** - Focal dropout",
            "**Papilledema** - Altered perfusion patterns"
        ],
        "normal_values": "Vessel density >55% peripapillary",
        "clinical_tip": "RPC vessel density may drop BEFORE RNFL thinning in glaucoma - earlier detection!",
        "image_url": None,
        "citation": "Peripapillary OCTA"
    }
}

if layer_select in vascular_layers:
    data = vascular_layers[layer_select]
    
    st.markdown(f"### {layer_select}")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown(f"**Location:** {data['location']}")
        st.markdown(f"**Supplies:** {data['supplies']}")
        st.markdown(f"**Shows:** {data['shows']}")
        st.markdown(f"**Normal values:** {data['normal_values']}")
        
        st.markdown("**Best for:**")
        for use in data['best_for']:
            st.markdown(f"- {use}")
    
    with col2:
        img, loaded = load_image_with_fallback(data['image_url'], layer_select, data['shows'])
        
        if loaded and img:
            st.image(img, caption=f"OCTA: {layer_select}", use_container_width=True)
            st.caption(f"📚 {data['citation']}")
        else:
            st.warning("🩸 Image loading from dataset...")
            with st.expander("What this layer would show"):
                st.markdown(f"""
                **Visible features:**
                {data['shows']}
                
                **Location:** {data['location']}
                
                **Supplies:** {data['supplies']}
                
                **Clinical applications:**
                """)
                for use in data['best_for']:
                    st.write(f"• {use}")
    
    st.success(f"💡 **Clinical Tip:** {data['clinical_tip']}")

st.markdown("---")

# FAZ Measurement
st.header("🎯 Foveal Avascular Zone (FAZ)")

st.markdown("""
The FAZ is the central area of the fovea with **no capillaries** - 
only cones for best central vision.

**Why FAZ matters clinically:**
""")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Normal FAZ:**
    - Area: 0.2-0.4 mm² (SCP)
    - Round or slightly oval
    - Clear borders
    - Indicates healthy macula
    """)
    
    # Normal FAZ image
    faz_normal_url = None
    img, loaded = load_image_with_fallback(faz_normal_url, "Normal FAZ", "Round FAZ")
    
    if loaded and img:
        st.image(img, caption="Normal FAZ", use_container_width=True)
    else:
        st.info("""
        **Normal FAZ appearance:**
        - Dark central circle (no flow)
        - Surrounding capillary ring
        - Symmetrical shape
        - 0.2-0.4 mm² area
        """)

with col2:
    st.markdown("""
    **Abnormal FAZ (Ischemia):**
    - Area: >0.6 mm² (enlarged)
    - Irregular borders
    - Capillary dropout around FAZ
    - Predicts poor vision
    """)
    
    # Enlarged FAZ image
    faz_enlarged_url = None
    img, loaded = load_image_with_fallback(faz_enlarged_url, "Enlarged FAZ", "Irregular FAZ")
    
    if loaded and img:
        st.image(img, caption="Enlarged FAZ (Ischemia)", use_container_width=True)
    else:
        st.info("""
        **Enlarged FAZ appearance:**
        - Large irregular dark area
        - Missing surrounding capillaries
        - Asymmetric shape
        - Often >0.6 mm²
        """)

st.warning("""
**Critical Clinical Pearl:**

**FAZ enlargement in DR/DME predicts:**
- Poor response to anti-VEGF treatment
- Limited visual recovery potential
- Need for adjusted patient expectations

**If FAZ >0.8 mm²:** Even if edema resolves completely, vision may plateau at 20/60-20/80.

**This is information you CANNOT get from OCT or fundus - only OCTA!**
""")

st.markdown("---")

# Vessel Density
st.header("📊 Vessel Density Measurements")

st.markdown("""
**Vessel density = percentage of image occupied by vessels**

Most OCTA devices automatically calculate this in different zones:
- Central 1mm circle (foveal)
- Inner ring (parafoveal)
- Outer ring (perifoveal)
""")

st.code("""
Normal Values (approximate):
- SCP: 45-55%
- DCP: 50-60%
- RPC (peripapillary): >55%

Disease Thresholds:
- Mild reduction: 40-45%
- Moderate reduction: 35-40%
- Severe reduction: <35%
""")

st.info("""
**Clinical applications of vessel density:**

**Diabetic Retinopathy:**
- DCP vessel density <45% = macular ischemia
- Predicts poor anti-VEGF response
- Guides expectations

**Glaucoma:**
- RPC vessel density <50% = nerve damage
- May precede RNFL thinning
- More sensitive than OCT structure alone

**Retinal Vein Occlusion:**
- Quantifies ischemia extent
- Predicts neovascularization risk
- Guides PRP decisions
""")

st.markdown("---")

# Clinical Decision Points
st.header("🎯 Key Clinical Decision Points")

decision = st.selectbox(
    "Select a clinical scenario:",
    [
        "DME with poor anti-VEGF response",
        "Normal OCT but unexplained vision loss",
        "Wet AMD vs. CSC differentiation",
        "Glaucoma with borderline OCT"
    ]
)

decisions = {
    "DME with poor anti-VEGF response": {
        "scenario": "Patient with DME, 3 monthly injections, edema improved but vision still 20/80",
        "octa_finding": "OCTA shows DCP vessel density 38%, FAZ area 0.9mm² (severely enlarged)",
        "interpretation": "Macular ISCHEMIA is limiting vision recovery, not persistent edema",
        "action": """
        **Management changes:**
        1. Explain realistic vision expectations (unlikely to improve beyond 20/60-20/80)
        2. Consider widefield OCTA to assess peripheral perfusion
        3. If extensive peripheral ischemia → PRP consideration
        4. Continue anti-VEGF for edema control but adjust expectations
        5. Document ischemia for disability evaluations if needed
        """
    },
    
    "Normal OCT but unexplained vision loss": {
        "scenario": "Patient complains of blurry vision, OCT shows normal thickness, no edema",
        "octa_finding": "OCTA reveals 40% SCP dropout, 50% DCP dropout, enlarged irregular FAZ",
        "interpretation": "Macular ISCHEMIA causing vision loss despite normal OCT structure",
        "action": """
        **Management changes:**
        1. Explains symptoms - ischemia doesn't cause edema/thickness changes
        2. Check peripheral perfusion with widefield imaging
        3. Consider PRP if extensive peripheral ischemia
        4. Realistic expectations - ischemia is not treatable with injections
        5. OCTA identified diagnosis that OCT missed!
        """
    }
}

if decision in decisions:
    data = decisions[decision]
    
    st.subheader(decision)
    
    st.info(f"**Scenario:** {data['scenario']}")
    st.warning(f"**OCTA Finding:** {data['octa_finding']}")
    st.success(f"**Interpretation:** {data['interpretation']}")
    
    with st.expander("Clinical Action Plan"):
        st.markdown(data['action'])

st.markdown("---")

# Key Takeaways
st.header("🎯 OCTA Fundamentals Summary")

st.success("""
**What you need to remember:**

1. **OCTA shows FLOW** without injection - game-changing technology

2. **Layer matters:**
   - SCP → Large vessels, microaneurysms visible
   - DCP → Affected FIRST in DR, predicts ischemia
   - Outer retina → Any flow = CNV (normally avascular)
   - CC → Type 1 CNV, atrophy prediction

3. **FAZ is critical:**
   - Normal: 0.2-0.4 mm²
   - Enlarged >0.6mm² = ischemia = poor prognosis
   - Explains why vision doesn't improve despite treatment

4. **Vessel density quantifies perfusion:**
   - Normal: 45-60% depending on layer
   - <40% = significant ischemia
   - Guides treatment expectations

5. **OCTA changes management:**
   - Identifies ischemia OCT misses
   - Distinguishes CNV from CSC
   - Predicts treatment response
   - Detects early glaucoma changes

**Start using OCTA tomorrow - it reveals what structural imaging cannot!**
""")

st.caption("📌 Practice next: Take the Artifact Quiz to test your skills →")
