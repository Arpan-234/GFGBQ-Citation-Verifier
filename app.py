import streamlit as st
import re
import requests
from urllib.parse import urlparse
import time
from collections import Counter

st.set_page_config(
    page_title="Citation Verifier",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .citation-box {
        border-left: 4px solid #1f77b4;
        padding: 15px;
        margin: 10px 0;
        background-color: #f0f2f6;
        border-radius: 5px;
    }
    .verified {
        border-left-color: #2ecc71 !important;
        background-color: #e8f5e9 !important;
    }
    .unverified {
        border-left-color: #e74c3c !important;
        background-color: #ffebee !important;
    }
    .unknown {
        border-left-color: #f39c12 !important;
        background-color: #fff3e0 !important;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Title and description
st.title("🔍 Citation Verification & Hallucination Detection")
st.markdown("""
**Problem Statement 3**: AI Hallucination and Citation Verification System

This tool analyzes AI-generated text to:
- Extract citations and URLs
- Verify if URLs are valid and accessible
- Detect potential hallucinations (unverifiable claims)
- Provide trust scoring for the content
""")

st.divider()

# Sidebar for configuration
with st.sidebar:
    st.header("⚡ Configuration")
    timeout_val = st.slider("URL Timeout (seconds)", 2, 10, 5)
    show_details = st.checkbox("Show detailed analysis", value=True)
    st.divider()
    st.markdown("""
    ### How it works:
    1. Paste AI-generated text
    2. System extracts URLs and citations
    3. Validates each URL
    4. Scores overall hallucination risk
    """)

# Main content area
tab1, tab2, tab3 = st.tabs(["Analyze", "Examples", "About"])

with tab1:
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        st.subheader("📄 Input Text")
        user_text = st.text_area(
            "Paste AI-generated text here:",
            height=200,
            placeholder="Example: According to Wikipedia (https://www.wikipedia.org), the Eiffel Tower was built in 1889...",
            label_visibility="collapsed"
        )
    
    with col2:
        st.subheader("📊 Quick Stats")
        if user_text:
            char_count = len(user_text)
            word_count = len(user_text.split())
            url_count = len(re.findall(r'https?://[^\s]+', user_text))
            
            st.metric("Characters", char_count)
            st.metric("Words", word_count)
            st.metric("URLs Found", url_count)
        else:
            st.info("Enter text to see statistics")
    
    if user_text:
        # Extract URLs
        url_pattern = r'https?://[^\s]+'
        urls = re.findall(url_pattern, user_text)
        
        # Clean URLs
        urls = [url.rstrip('.,;:!?\'"') for url in urls]
        urls = list(set(urls))  # Remove duplicates
        
        # Extract citations in brackets
        citation_pattern = r'\[([^\]]+)\]'
        citations = re.findall(citation_pattern, user_text)
        
        st.divider()
        st.subheader("🔍 Verification Results")
        
        if urls or citations:
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Citations Found", len(citations) + len(urls))
            with col2:
                st.metric("URLs Found", len(urls))
            with col3:
                st.metric("Potential Issues", "Checking...")
            
            st.divider()
            
            if urls:
                st.subheader("🔗 URL Verification")
                
                verified_urls = []
                unverified_urls = []
                
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                for idx, url in enumerate(urls):
                    status_text.text(f"Checking URL {idx+1}/{len(urls)}: {url[:50]}...")
                    
                    try:
                        response = requests.head(url, timeout=timeout_val, allow_redirects=True)
                        if 200 <= response.status_code < 400:
                            verified_urls.append((url, response.status_code, "Valid"))
                        else:
                            unverified_urls.append((url, response.status_code, "Invalid Status"))
                    except requests.exceptions.Timeout:
                        unverified_urls.append((url, "Timeout", "Timeout"))
                    except requests.exceptions.ConnectionError:
                        unverified_urls.append((url, "No Connection", "Unreachable"))
                    except Exception as e:
                        unverified_urls.append((url, str(type(e).__name__), "Error"))
                    
                    progress_bar.progress((idx + 1) / len(urls))
                    time.sleep(0.1)
                
                status_text.empty()
                progress_bar.empty()
                
                # Display verified URLs
                if verified_urls:
                    st.success(f"✅ **{len(verified_urls)} Verified URL(s)**")
                    for url, status, result in verified_urls:
                        with st.container():
                            col1, col2 = st.columns([4, 1])
                            with col1:
                                st.markdown(f"🟢 `{url}`")
                            with col2:
                                st.caption(f"Status: {status}")
                
                # Display unverified URLs
                if unverified_urls:
                    st.warning(f"⚠️ **{len(unverified_urls)} Unverified URL(s)**")
                    for url, status, result in unverified_urls:
                        with st.container():
                            col1, col2 = st.columns([4, 1])
                            with col1:
                                st.markdown(f"🔴 `{url}`")
                            with col2:
                                st.caption(f"Issue: {result}")
            
            if citations:
                st.subheader("📚 Citations Detected")
                for i, citation in enumerate(citations, 1):
                    st.markdown(f"{i}. {citation}")
            
            # Hallucination Risk Assessment
            st.divider()
            st.subheader("⚠️ Hallucination Risk Assessment")
            
            total_citations = len(urls) + len(citations)
            verified_count = len(verified_urls)
            unverified_count = len(unverified_urls)
            
            if total_citations > 0:
                verification_rate = (verified_count / total_citations) * 100
            else:
                verification_rate = 0
            
            # Risk scoring
            if verification_rate >= 80:
                risk_level = "LOW"
                risk_color = "green"
                risk_score = verification_rate
            elif verification_rate >= 50:
                risk_level = "MEDIUM"
                risk_color = "orange"
                risk_score = 100 - verification_rate
            else:
                risk_level = "HIGH"
                risk_color = "red"
                risk_score = 100 - verification_rate
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Verification Rate", f"{verification_rate:.1f}%")
            with col2:
                st.metric("Risk Level", risk_level)
            with col3:
                st.metric("Trustworthiness", f"{risk_score:.1f}%")
            
            # Visualization
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Citation Status Distribution")
                status_data = {
                    'Verified': verified_count,
                    'Unverified': unverified_count,
                    'Not Checked': total_citations - verified_count - unverified_count
                }
                st.bar_chart(status_data)
            
            with col2:
                st.markdown("### Trustworthiness Score")
                st.progress(verification_rate / 100)
                if verification_rate >= 80:
                    st.success("✅ This content appears TRUSTWORTHY")
                elif verification_rate >= 50:
                    st.warning("⚠️ This content has MIXED RELIABILITY")
                else:
                    st.error("❌ This content requires CAREFUL VERIFICATION")
            
            if show_details:
                with st.expander("📋 Detailed Analysis Report"):
                    st.json({
                        "total_citations": total_citations,
                        "verified_citations": verified_count,
                        "unverified_citations": unverified_count,
                        "verification_rate": f"{verification_rate:.2f}%",
                        "risk_assessment": risk_level,
                        "recommendation": "Verify all unverified citations before using this content"
                    })
        else:
            st.info("No URLs or citations found in the text.")
    else:
        st.info("👆 Enter some text above to analyze it for citations and verify URLs.")

with tab2:
    st.subheader("Example Texts")
    
    example1 = """According to Wikipedia (https://en.wikipedia.org/wiki/Eiffel_Tower), the Eiffel Tower was built in 1889 for the 
World's Fair. The structure was designed by Gustave Eiffel. The tower stands 330 meters tall (https://www.eiffel-tower.com). 
It has become one of the most iconic landmarks in the world, attracting millions of visitors annually from organizations like 
the UNESCO (https://www.unesco.org). The tower was originally intended to be a temporary structure."""
    
    example2 = """Artificial Intelligence was invented by researchers at MIT in 1956 (https://non-existent-url-12345.com/ai-history). 
The first AI chatbot, ChatGPT, was released in 2020 by researchers at Stanford University (https://invalid.example.com/chatgpt). 
According to leading experts (no source provided), AI will achieve human-level intelligence within 2 years."""
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📄 Load Example 1 (Verified)"):
            st.session_state.example_text = example1
            st.rerun()
    
    with col2:
        if st.button("📄 Load Example 2 (Problematic)"):
            st.session_state.example_text = example2
            st.rerun()
    
    st.divider()
    st.markdown("### Example Analysis:")
    st.markdown("""
    **Example 1**: Contains verifiable, well-known facts with real website citations. Most URLs should be accessible.
    
    **Example 2**: Contains false claims and broken/non-existent URLs. This demonstrates typical hallucinations where 
    the AI generates plausible-sounding but incorrect information with fake citations.
    """)

with tab3:
    st.subheader("About This Tool")
    st.markdown("""
    ### AI Hallucination & Citation Verification System
    
    **Submission for**: ByteQuest 2025 - Problem Statement 3
    
    **Problem**: AI models often generate plausible-sounding but false information (hallucinations) with invented citations.
    
    **Solution**: This tool automatically:
    1. **Extracts** URLs and citations from text
    2. **Validates** each URL's accessibility
    3. **Scores** content trustworthiness
    4. **Flags** potential hallucinations
    
    **Key Features**:
    - Real-time URL verification
    - Citation extraction and analysis
    - Hallucination risk scoring
    - Detailed verification reports
    - Support for multiple URL formats
    
    **Technology Stack**:
    - Streamlit: Web interface
    - Requests: URL validation
    - RegEx: Pattern matching
    
    **Use Cases**:
    - Fact-checking AI-generated content
    - Academic integrity verification
    - Content reliability assessment
    - Research paper validation
    
    ---
    
    Built for ByteQuest 2025 Hackathon
    """)
    
    st.divider()
    st.markdown("""
    **Team**: Individual Submission  
    **Repository**: https://github.com/Arpan-234/GFGBQ-Citation-Verifier  
    **Status**: 🚀 Ready for Production  
    """)
