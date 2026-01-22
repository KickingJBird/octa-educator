"""
Artifact Recognition Quiz
Interactive quiz for identifying common artifacts in OCT/OCTA/En Face
"""

import streamlit as st
from PIL import Image
import requests
from io import BytesIO

st.set_page_config(page_title="Artifact Quiz", page_icon="⚠️", layout="wide")

st.title("⚠️ Artifact Recognition Quiz")
st.subheader("Test Your Knowledge")

st.markdown("""
**Artifact recognition is CRITICAL!** Studies show **97.3% of OCTA images contain at least one artifact**.

This interactive quiz tests your ability to identify common artifacts across all modalities.
""")

st.markdown("---")

# Initialize session state
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'answered' not in st.session_state:
    st.session_state.answered = False
if 'selected_answer' not in st.session_state:
    st.session_state.selected_answer = None

# Helper function
def load_image_with_fallback(url, artifact_type):
    """Try to load artifact image"""
    try:
        if url and url.startswith('http'):
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                img = Image.open(BytesIO(response.content))
                return img, True
    except:
        pass
    return None, False

# Quiz questions database
quiz_questions = [
    {
        "id": 1,
        "modality": "OCTA",
        "image_url": None,  # Add: "https://i.imgur.com/..."
        "question": "What artifact is present in this OCTA image?",
        "options": [
            "Motion artifact",
            "Projection artifact",
            "Segmentation error",
            "Shadow artifact"
        ],
        "correct": "Motion artifact",
        "explanation": """
**Motion artifact** presents as horizontal white lines or bands across the image.

**Causes:**
- Patient eye movement during scan
- Poor fixation
- Microsaccades

**Appearance:**
- Horizontal or vertical white streaks
- Vessel discontinuities
- Decorrelation from movement (not true flow)

**Solution:**
- Ensure good fixation
- Use eye tracking if available
- Retake scan if extensive
- Real-time motion correction (newer devices)

**Prevalence:** Most common OCTA artifact (93% of scans show some motion)
        """,
        "learning_point": "Motion artifacts are the #1 OCTA artifact. Always check for horizontal lines!",
        "image_description": """
**What motion artifact looks like:**
- Bright horizontal white bands cutting across vessels
- Vessel segments appear disconnected
- Flow signal disrupted in stripes
- Pattern follows eye movement direction
        """
    },
    
    {
        "id": 2,
        "modality": "OCTA",
        "image_url": None,
        "question": "This OCTA image of the deep capillary plexus shows:",
        "options": [
            "Normal deep vessels",
            "Projection artifact from superficial vessels",
            "True deep plexus neovascularization",
            "Severe diabetic retinopathy"
        ],
        "correct": "Projection artifact from superficial vessels",
        "explanation": """
**Projection artifact** occurs when superficial vessels cast "shadows" appearing as false signal in deeper slabs.

**Causes:**
- Light scattering from large superficial vessels
- Incomplete projection removal algorithm
- Very dense superficial networks

**Appearance:**
- Deep vessels look TOO organized (match superficial pattern)
- Vessel caliber seems too large for deep plexus
- Pattern exactly matches superficial slab

**Detection:**
- Compare superficial and deep slabs side-by-side
- Deep vessels that perfectly match SCP = projection
- Look at B-scan - true vessels have flow; projection has none

**Solution:**
- Use projection removal algorithms (most devices have this)
- Rely on B-scan correlation
- Newer devices have better projection removal
        """,
        "learning_point": "Always compare SCP and DCP - matching patterns suggest projection artifact!",
        "image_description": """
**What projection artifact looks like:**
- Deep plexus vessels suspiciously organized
- Pattern identical to superficial plexus
- Large vessels visible in "capillary-only" layer
- Flow signal weaker than true vessels
        """
    },
    
    {
        "id": 3,
        "modality": "En Face",
        "image_url": None,
        "question": "What is wrong with this En Face image?",
        "options": [
            "Nothing - normal image",
            "Segmentation error (wrong boundaries)",
            "Patient has severe pathology",
            "Poor image quality only"
        ],
        "correct": "Segmentation error (wrong boundaries)",
        "explanation": """
**Segmentation error** occurs when automated algorithms incorrectly identify retinal layer boundaries.

**Most common in:**
- Pathologic retinas (fluid, atrophy, disruption)
- Severe edema displacing layers
- Thin retinas (high myopia, atrophy)
- Poor quality scans

**Appearance:**
- En Face slab shows unexpected structures
- Bright hyporeflective areas where shouldn't be
- Dark areas in typically bright layers
- "Doesn't make sense" appearance

**Detection:**
- ALWAYS verify segmentation on B-scan first
- Check that boundary lines follow correct layers
- Look for crossing or merged boundaries

**Solution:**
- Manually adjust segmentation boundaries
- Use "correction" mode on device
- May need to exclude that scan if uncorrectable
        """,
        "learning_point": "NEVER trust automated segmentation in diseased eyes - verify on B-scan first!",
        "image_description": """
**What segmentation error looks like:**
- En Face slab appears jumbled or chaotic
- Bright areas where should be dark
- Boundaries on B-scan clearly wrong
- Segmentation lines crossing layers
        """
    },
    
    {
        "id": 4,
        "modality": "OCT B-scan",
        "image_url": None,
        "question": "The dark area below this hyperreflective lesion represents:",
        "options": [
            "Subretinal fluid",
            "Shadow artifact from blocking",
            "Choroidal neovascularization",
            "True choroidal lesion"
        ],
        "correct": "Shadow artifact from blocking",
        "explanation": """
**Shadow artifact** occurs when structures ABOVE block OCT signal from reaching deeper layers.

**Common causes:**
- Drusen (most common)
- Hemorrhage
- Pigment
- Dense exudates
- Epiretinal membrane

**Appearance:**
- Signal void (dark area) beneath blocking structure
- Hyporeflective column extending downward
- Corresponds exactly to structure above

**Clinical impact:**
- Can mimic choroidal lesion (scary!)
- Can hide true pathology beneath
- Must correlate with B-scan to identify

**Solution:**
- Always check B-scan for what's causing shadow
- Look for corresponding bright structure above
- En Face at multiple depths to map structure
        """,
        "learning_point": "Shadows mimic deeper pathology - always find what's casting the shadow!",
        "image_description": """
**What shadow artifact looks like:**
- Dark vertical column beneath bright lesion
- Signal dropout extending to choroid
- Bright drusen or hemorrhage above
- Shadow width matches structure above
        """
    },
    
    {
        "id": 5,
        "modality": "OCTA",
        "image_url": None,
        "question": "The area of absent flow centrally is most likely:",
        "options": [
            "Macular ischemia",
            "Normal foveal avascular zone (FAZ)",
            "Artifact from poor fixation",
            "Choroidal neovascularization"
        ],
        "correct": "Normal foveal avascular zone (FAZ)",
        "explanation": """
**The FAZ (foveal avascular zone) is NORMAL** - it's the capillary-free zone at the fovea center.

**Why it exists:**
- Central fovea contains only CONES (no capillaries)
- Allows maximum light to reach photoreceptors
- Essential for best visual acuity

**Normal FAZ:**
- Area: 0.2-0.4 mm²
- Round or slightly oval shape
- Clear, well-defined borders
- Present on SCP and DCP (slightly larger on DCP)

**Abnormal FAZ (pathologic):**
- Area >0.6 mm² (enlarged = ischemia)
- Irregular, jagged borders
- Surrounding capillary dropout
- Asymmetric shape

**Clinical relevance:**
- Normal FAZ = healthy macula
- Enlarged FAZ = macular ischemia, poor prognosis
        """,
        "learning_point": "Not all 'absent flow' is pathologic - the FAZ is supposed to be dark!",
        "image_description": """
**What normal FAZ looks like:**
- Small central dark circle (no flow)
- Surrounded by dense capillary ring
- Symmetric, round shape
- Size about 0.3mm² (depends on slab)
        """
    }
]

# Display progress
total_questions = len(quiz_questions)
current_q = st.session_state.current_question

if current_q < total_questions:
    # Progress bar
    progress = current_q / total_questions
    st.progress(progress, text=f"Question {current_q + 1} of {total_questions}")
    
    # Score display
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Completed", f"{current_q}/{total_questions}")
    with col2:
        st.metric("Score", f"{st.session_state.quiz_score}/{current_q if current_q > 0 else 1}")
    with col3:
        if current_q > 0:
            percentage = (st.session_state.quiz_score / current_q) * 100
            st.metric("Accuracy", f"{percentage:.0f}%")
    
    st.markdown("---")
    
    # Current question
    question = quiz_questions[current_q]
    
    # Modality badge
    modality_icons = {"OCTA": "🩸", "En Face": "🔍", "OCT B-scan": "📊"}
    st.markdown(f"### {modality_icons.get(question['modality'], '📷')} {question['modality']} Artifact")
    
    # Display image or description
    col1, col2 = st.columns([2, 1])
    
    with col1:
        img, loaded = load_image_with_fallback(question['image_url'], question['correct'])
        
        if loaded and img:
            st.image(img, caption=f"Question {current_q + 1}", use_container_width=True)
        else:
            st.warning("📷 Image loading from dataset...")
            with st.expander("Image Description (Visual Learning Mode)"):
                st.markdown(question['image_description'])
                st.info("""
                **Learning Mode:** Even without the image, you can learn what to look for!
                The description above tells you the key features to recognize.
                """)
    
    with col2:
        st.markdown(f"### Question {current_q + 1}")
        st.write(question['question'])
        
        # Answer selection
        if not st.session_state.answered:
            answer = st.radio(
                "Select your answer:",
                question['options'],
                key=f"question_{current_q}"
            )
            
            if st.button("Submit Answer", type="primary"):
                st.session_state.selected_answer = answer
                st.session_state.answered = True
                
                if answer == question['correct']:
                    st.session_state.quiz_score += 1
                
                st.rerun()
        
        else:
            # Show result
            if st.session_state.selected_answer == question['correct']:
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Incorrect. Correct answer: {question['correct']}")
            
            # Show explanation
            with st.expander("📖 Explanation", expanded=True):
                st.markdown(question['explanation'])
            
            st.info(f"💡 **Key Learning:** {question['learning_point']}")
            
            # Next button
            if st.button("Next Question →", type="primary"):
                st.session_state.current_question += 1
                st.session_state.answered = False
                st.session_state.selected_answer = None
                st.rerun()

else:
    # Quiz complete
    st.success("🎉 Quiz Complete!")
    
    final_score = st.session_state.quiz_score
    final_percentage = (final_score / total_questions) * 100
    
    # Display final score
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Final Score", f"{final_score}/{total_questions}")
    with col2:
        st.metric("Percentage", f"{final_percentage:.0f}%")
    with col3:
        if final_percentage >= 90:
            grade = "A - Excellent"
            color = "🟢"
        elif final_percentage >= 80:
            grade = "B - Very Good"
            color = "🟢"
        elif final_percentage >= 70:
            grade = "C - Good"
            color = "🟡"
        else:
            grade = "D - Needs Review"
            color = "🔴"
        st.metric("Grade", f"{color} {grade}")
    
    st.markdown("---")
    
    # Performance feedback
    if final_percentage >= 90:
        st.success("""
        **🌟 Outstanding Performance!**
        
        You have excellent artifact recognition skills. You're ready to confidently interpret 
        OCT, OCTA, and En Face images in clinical practice.
        """)
    elif final_percentage >= 80:
        st.success("""
        **✅ Very Good!**
        
        Strong understanding of artifacts. Review the questions you missed to strengthen further.
        """)
    elif final_percentage >= 70:
        st.info("""
        **📚 Good Start**
        
        You're developing skills. Review explanations and consider retaking the quiz.
        """)
    else:
        st.warning("""
        **📖 Needs More Practice**
        
        Artifact recognition takes practice. Review carefully and retake the quiz.
        """)
    
    # Restart button
    st.markdown("---")
    if st.button("🔄 Retake Quiz", type="primary"):
        st.session_state.quiz_score = 0
        st.session_state.current_question = 0
        st.session_state.answered = False
        st.session_state.selected_answer = None
        st.rerun()

# Bottom tips
st.markdown("---")
st.caption("""
📌 **Study Tips:**
- Motion artifacts = horizontal lines (most common)
- Projection artifacts = deep matches superficial (compare slabs)
- Segmentation errors = verify boundaries on B-scan always
- Shadow artifacts = look for blocking structure above
- FAZ is normal (don't mistake for pathology!)
""")
