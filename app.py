import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import google.generativeai as genai
import os
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

# Configure Gemini AI
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Page configuration
st.set_page_config(
    page_title="AI YouTube Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS for beautiful UI
st.markdown("""
    <style>
    /* Main App Styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header Styling */
    .main-header {
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(135deg, #FF0000 0%, #FF6B6B 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        animation: fadeIn 1s ease-in;
    }
    
    .sub-header {
        font-size: 1.3rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 500;
        animation: fadeIn 1.5s ease-in;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 2rem;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 4px solid #667eea;
        padding-bottom: 0.8rem;
        animation: slideIn 0.5s ease-out;
    }
    
    /* Key Points Card */
    .key-point {
        background: linear-gradient(135deg, #E3F2FD 0%, #BBDEFB 100%);
        padding: 1.5rem;
        border-left: 6px solid #2196F3;
        margin: 0.8rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .key-point:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.15);
    }
    
    /* Quiz Card */
    .quiz-question {
        background: linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%);
        padding: 2rem;
        border-left: 6px solid #FF9800;
        margin: 1.2rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .quiz-question:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.15);
    }
    
    /* Success Box */
    .success-box {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
        padding: 1.5rem;
        border-left: 6px solid #4CAF50;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        font-size: 1.05rem;
        line-height: 1.8;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideIn {
        from { 
            transform: translateX(-20px);
            opacity: 0;
        }
        to { 
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.2);
    }
    
    /* Input Field */
    .stTextInput>div>div>input {
        border-radius: 10px;
        border: 2px solid #667eea;
        padding: 0.75rem;
        font-size: 1rem;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        font-weight: 600;
    }
    
    /* Sidebar Styling */
    .css-1d391kg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Video Container */
    .stVideo {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        margin: 2rem 0;
    }
    
    /* Info/Warning Boxes */
    .stAlert {
        border-radius: 12px;
        border-left-width: 6px;
    }
    </style>
""", unsafe_allow_html=True)

def extract_video_id(url):
    """Extract video ID from YouTube URL"""
    patterns = [
        r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
        r'(?:embed\/)([0-9A-Za-z_-]{11})',
        r'^([0-9A-Za-z_-]{11})$'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def get_transcript(video_id):
    """Get transcript from YouTube video"""
    try:
        api = YouTubeTranscriptApi()
        # Try multiple languages - English first, then Hindi
        try:
            transcript_list = api.fetch(video_id, languages=['en'])
        except:
            # If English not available, try Hindi
            transcript_list = api.fetch(video_id, languages=['hi'])
        
        transcript = " ".join([item.text for item in transcript_list])
        return transcript
    except TranscriptsDisabled:
        return None
    except NoTranscriptFound:
        return None
    except Exception as e:
        return None

def generate_summary(transcript):
    """Generate summary using Gemini AI"""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        prompt = f"""
        You are an expert educational content analyzer. Analyze the following video transcript and provide a comprehensive summary.
        
        Guidelines:
        - Create a well-structured summary covering all major topics
        - Use clear, academic language
        - Organize information logically
        - Keep it concise but complete (300-500 words)
        
        Transcript:
        {transcript[:8000]}
        
        Provide only the summary, no additional text.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating summary: {str(e)}"

def generate_key_points(transcript):
    """Generate key learning points using Gemini AI"""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        prompt = f"""
        You are an expert educational content analyzer. Extract the most important learning points from this video transcript.
        
        Guidelines:
        - Identify 8-12 core concepts or key takeaways
        - Each point should be concise and actionable
        - Focus on the most critical information for learning
        - Format each point clearly
        
        Transcript:
        {transcript[:8000]}
        
        Provide key points in this format:
        • Point 1
        • Point 2
        (and so on)
        
        Provide only the key points, no additional text.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating key points: {str(e)}"

def generate_quiz(transcript):
    """Generate exactly 10 quiz questions using Gemini AI"""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        prompt = f"""
        You are an expert educational assessment creator. Create EXACTLY 10 multiple-choice quiz questions based on the video transcript.
        
        Requirements:
        - Create EXACTLY 10 questions, no more, no less
        - Each question should test understanding of key concepts
        - Provide 4 options (A, B, C, D) for each question
        - Clearly mark the correct answer
        - Questions should range from easy to moderate difficulty
        - Cover different topics from the transcript
        
        Transcript:
        {transcript[:8000]}
        
        Format EXACTLY as follows for each question:
        
        Question 1: [Question text]
        A) [Option A]
        B) [Option B]
        C) [Option C]
        D) [Option D]
        Correct Answer: [A/B/C/D]
        
        [blank line]
        
        Question 2: [Question text]
        ...and so on
        
        Remember: EXACTLY 10 questions. Provide only the quiz, no additional text.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating quiz: {str(e)}"

# Main App
def main():
    # Header
    st.markdown('<div class="main-header">🎓 AI YouTube Learning Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Transform any YouTube video into a complete learning package with AI-powered summaries, key points, and quizzes!</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/color/200/youtube-play.png", width=150)
        st.markdown("### 📚 About This Tool")
        st.info("""
        This AI-powered system helps you learn faster by:
        
        ✅ Extracting video transcripts automatically
        
        ✅ Generating comprehensive summaries
        
        ✅ Highlighting key learning points
        
        ✅ Creating 10 quiz questions for self-assessment
        
        Perfect for students, educators, and lifelong learners!
        """)
        
        st.markdown("### 🔑 How to Use")
        st.markdown("""
        1. Enter YouTube video URL
        2. Click 'Analyze Video'
        3. Get instant summary, key points, and quiz
        4. Learn efficiently!
        """)
        
        st.markdown("---")
        st.markdown("**Powered by:**")
        st.markdown("• Google Gemini AI")
        st.markdown("• YouTube Transcript API")
        st.markdown("• Streamlit")
    
    # Main content
    st.markdown("---")
    
    # Input section
    col1, col2 = st.columns([3, 1])
    with col1:
        video_url = st.text_input(
            "🔗 Enter YouTube Video URL:",
            placeholder="https://www.youtube.com/watch?v=VIDEO_ID",
            help="Paste the full YouTube video URL here"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        analyze_button = st.button("🚀 Analyze Video", type="primary", use_container_width=True)
    
    # Process video when button is clicked
    if analyze_button:
        if not video_url:
            st.error("⚠️ Please enter a YouTube video URL")
            return
        
        # Check if API key is set
        if not os.getenv("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY") == "your_gemini_api_key_here":
            st.error("⚠️ Please set your GEMINI_API_KEY in the .env file")
            st.info("""🔑 **How to get your FREE API Key:**
            
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key
5. Open the `.env` file in this project
6. Replace `your_gemini_api_key_here` with your actual key
7. Save and restart the app
            """)
            return
        
        # Extract video ID
        video_id = extract_video_id(video_url)
        
        if not video_id:
            st.error("⚠️ Invalid YouTube URL. Please check and try again.")
            return
        
        # Show video
        st.markdown("---")
        st.markdown("### 📺 Video Preview")
        st.video(f"https://www.youtube.com/watch?v={video_id}")
        
        # Progress tracking
        with st.spinner("🔄 Extracting transcript..."):
            transcript = get_transcript(video_id)
        
        if not transcript:
            st.error("❌ Could not extract transcript. The video might not have captions available or might be private.")
            st.info("""💡 **How to fix this:**
            
1. Choose a video that has **captions/subtitles** enabled on YouTube
2. Check if the video is **public** (not private)
3. Look for the CC (closed captions) icon on YouTube videos

**Try these working examples:**
- Python Tutorial: https://www.youtube.com/watch?v=kqtD5dpn9C8
- Science Video: https://www.youtube.com/watch?v=yaqe1qesQ8c
- Any TED Talk or Khan Academy video
            """)
            return
        
        st.success(f"✅ Transcript extracted successfully! ({len(transcript.split())} words)")
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs(["📝 Summary", "🎯 Key Points", "📋 Quiz", "📄 Full Transcript"])
        
        # Tab 1: Summary
        with tab1:
            st.markdown('<div class="section-header">📝 AI-Generated Summary</div>', unsafe_allow_html=True)
            with st.spinner("🤖 Generating comprehensive summary..."):
                summary = generate_summary(transcript)
            
            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.markdown(summary)
            st.markdown('</div>', unsafe_allow_html=True)
            
            if st.button("📥 Download Summary", key="download_summary"):
                st.download_button(
                    label="Download Summary as Text",
                    data=summary,
                    file_name=f"summary_{video_id}.txt",
                    mime="text/plain"
                )
        
        # Tab 2: Key Points
        with tab2:
            st.markdown('<div class="section-header">🎯 Key Learning Points</div>', unsafe_allow_html=True)
            with st.spinner("🤖 Extracting key learning points..."):
                key_points = generate_key_points(transcript)
            
            st.markdown('<div class="key-point">', unsafe_allow_html=True)
            st.markdown(key_points)
            st.markdown('</div>', unsafe_allow_html=True)
            
            if st.button("📥 Download Key Points", key="download_keypoints"):
                st.download_button(
                    label="Download Key Points as Text",
                    data=key_points,
                    file_name=f"key_points_{video_id}.txt",
                    mime="text/plain"
                )
        
        # Tab 3: Quiz
        with tab3:
            st.markdown('<div class="section-header">📋 Self-Assessment Quiz (10 Questions)</div>', unsafe_allow_html=True)
            st.info("💡 Test your understanding with these AI-generated questions based on the video content!")
            
            with st.spinner("🤖 Generating 10 quiz questions..."):
                quiz = generate_quiz(transcript)
            
            st.markdown('<div class="quiz-question">', unsafe_allow_html=True)
            st.markdown(quiz)
            st.markdown('</div>', unsafe_allow_html=True)
            
            if st.button("📥 Download Quiz", key="download_quiz"):
                st.download_button(
                    label="Download Quiz as Text",
                    data=quiz,
                    file_name=f"quiz_{video_id}.txt",
                    mime="text/plain"
                )
        
        # Tab 4: Full Transcript
        with tab4:
            st.markdown('<div class="section-header">📄 Full Video Transcript</div>', unsafe_allow_html=True)
            st.text_area("Transcript", transcript, height=400)
            
            if st.button("📥 Download Transcript", key="download_transcript"):
                st.download_button(
                    label="Download Transcript as Text",
                    data=transcript,
                    file_name=f"transcript_{video_id}.txt",
                    mime="text/plain"
                )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>Made with ❤️ for learners everywhere | Powered by AI 🤖</p>
        <p style='font-size: 0.8rem;'>© 2026 AI YouTube Learning Assistant</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
