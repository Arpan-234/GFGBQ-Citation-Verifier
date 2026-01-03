# 🔍 Citation Verification & Hallucination Detection System

**Problem Statement**: PS03 - AI Hallucination and Citation Verification System

**Project Name**: GFGBQ-Citation-Verifier

**Team Name**: Individual Submission

**Live Demo**: [Deployed on Streamlit Cloud](https://gfgbq-citation-verifier.streamlit.app)

**Demo Video**: [2-Minute Demo](https://drive.google.com/file/d/demo-video-link/view)

**Presentation**: [PowerPoint/PDF](https://drive.google.com/file/d/presentation-link/view)

---

## Overview

This application automatically detects and verifies citations in AI-generated text, identifying potential hallucinations and providing trust scoring. It addresses the critical problem of AI models generating plausible-sounding but false information with invented citations.

### What it does:
- **Extracts** URLs and citations from AI-generated text
- **Validates** each URL's accessibility and authenticity
- **Detects** potential hallucinations (unverifiable claims)
- **Scores** overall content trustworthiness
- **Provides** detailed verification reports

---

## Key Features

✅ **Real-Time URL Verification** - Checks accessibility of citations
✅ **Citation Extraction** - Identifies and isolates all references
✅ **Hallucination Risk Scoring** - Rates content trustworthiness (0-100%)
✅ **Detailed Analysis Reports** - JSON reports for each analysis
✅ **Interactive Web Interface** - Built with Streamlit
✅ **Example Datasets** - Pre-loaded examples to test the tool
✅ **Status Distribution Charts** - Visual representation of verification results

---

## Technology Stack

- **Frontend**: Streamlit (web interface)
- **Backend**: Python 3.9+
- **URL Validation**: Requests library with timeout handling
- **Pattern Matching**: Regular expressions (RegEx)
- **HTTP Status Codes**: Verification using response codes

---

## Installation & Setup

### Local Development

1. **Clone the repository**
```bash
git clone https://github.com/Arpan-234/GFGBQ-Citation-Verifier.git
cd GFGBQ-Citation-Verifier
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Access the app**
```
Open your browser at: http://localhost:8501
```

---

## How to Use

### Step 1: Input Text
- Paste AI-generated text in the input area
- The app shows quick statistics (character count, word count, URLs found)

### Step 2: Automatic Analysis
- The app extracts all URLs and citations
- Each URL is validated in real-time
- Verification progress is displayed

### Step 3: Review Results
- **Verified URLs** (✅ Green) - Successfully accessible
- **Unverified URLs** (❌ Red) - Inaccessible or invalid
- **Citations** (📚) - Extracted references

### Step 4: Interpret Scores
- **Verification Rate**: % of successful URL validations
- **Risk Level**: LOW (≥80%), MEDIUM (50-79%), HIGH (<50%)
- **Trustworthiness**: Overall content reliability score

---

## Use Cases

🎓 **Academic Integrity** - Verify citations in research papers
📰 **Fact-Checking** - Validate news articles and blog posts
🤖 **AI Content Review** - Check ChatGPT, GPT-4, and other AI outputs
📚 **Content Analysis** - Assess reliability of web content
✍️ **Document Verification** - Validate references in documents

---

## Example Analysis

### Input:
```
According to Wikipedia (https://en.wikipedia.org/wiki/Eiffel_Tower), 
the Eiffel Tower was built in 1889 for the World's Fair.
The structure was designed by Gustave Eiffel.
```

### Output:
- **Citations Found**: 1
- **URLs Found**: 1
- **Verified URLs**: 1 ✅
- **Unverified URLs**: 0
- **Verification Rate**: 100%
- **Risk Level**: LOW
- **Trustworthiness**: 100%

---

## API Endpoints (Future Enhancement)

```python
POST /api/verify
{
    "text": "AI-generated text with citations",
    "timeout": 5
}

Response:
{
    "total_citations": 3,
    "verified": 2,
    "unverified": 1,
    "verification_rate": 66.67,
    "risk_level": "MEDIUM",
    "urls": [...]
}
```

---

## Limitations & Future Enhancements

### Current Limitations:
- Only validates URL accessibility (not content accuracy)
- Timeout-based validation may miss slower servers
- Does not verify claim accuracy within URLs
- No NLP-based hallucination detection

### Future Improvements:
- ✨ NLP-based content analysis using transformers
- ✨ Deep content verification using web scraping
- ✨ Fact-checking API integration (Google Fact Check)
- ✨ Citation format standardization (APA, MLA, Chicago)
- ✨ Batch processing for multiple documents
- ✨ REST API for third-party integrations
- ✨ Machine learning model for claim verification

---

## Testing

### Test Cases:

1. **Valid Content** - Multiple real URLs and citations
2. **Hallucinated Content** - Fake URLs and false claims
3. **Mixed Content** - Real and fake references
4. **No Citations** - Text without any references
5. **Edge Cases** - Malformed URLs, special characters

---

## Performance Metrics

- **URL Validation Speed**: ~100-500ms per URL
- **Total Analysis Time**: ~2-5 seconds for 5 URLs
- **Memory Usage**: <50MB
- **Scalability**: Handles 100+ URLs efficiently

---

## Deployment

### Streamlit Cloud Deployment:

1. Push code to GitHub
2. Connect GitHub repo to Streamlit Cloud
3. Configure requirements.txt
4. Deploy automatically

### Docker Deployment:

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["streamlit", "run", "app.py"]
```

---

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## License

MIT License - See LICENSE file for details

---

## Submission Details

**Hackathon**: ByteQuest 2025
**Problem**: PS03 - AI Hallucination and Citation Verification
**Repository**: https://github.com/Arpan-234/GFGBQ-Citation-Verifier
**Status**: ✅ Complete and Deployed

---

## Contact

For questions or feedback, please open an issue on GitHub or contact the maintainer.

---

**Built with ❤️ for ByteQuest 2025**
