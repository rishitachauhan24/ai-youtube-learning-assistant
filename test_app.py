from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print(f"API Key loaded: {api_key[:20]}..." if api_key else "API Key NOT found!")

# Configure Gemini
genai.configure(api_key=api_key)

# Test video
video_id = "kqtD5dpn9C8"
print(f"\nTesting video: https://www.youtube.com/watch?v={video_id}")

# Extract transcript
print("\n1. Extracting transcript...")
try:
    api = YouTubeTranscriptApi()
    transcript_list = api.fetch(video_id)
    transcript = " ".join([item.text for item in transcript_list])
    print(f"SUCCESS! Extracted {len(transcript)} characters ({len(transcript.split())} words)")
    print(f"First 100 chars: {transcript[:100]}...")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

# Generate summary
print("\n2. Generating AI Summary...")
try:
    model = genai.GenerativeModel('gemini-flash-latest')
    prompt = f"Summarize this video transcript in 50 words:\n\n{transcript[:3000]}"
    response = model.generate_content(prompt)
    print(f"SUCCESS!\n\nSUMMARY:\n{response.text}")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

# Generate key points
print("\n3. Generating Key Points...")
try:
    prompt2 = f"Extract 3 key points from this transcript:\n\n{transcript[:3000]}\n\nFormat: • Point 1\n• Point 2\n• Point 3"
    response2 = model.generate_content(prompt2)
    print(f"SUCCESS!\n\nKEY POINTS:\n{response2.text}")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

print("\n" + "="*60)
print("ALL TESTS PASSED! Your app should work perfectly!")
print("="*60)
