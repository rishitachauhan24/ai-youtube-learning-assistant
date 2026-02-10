from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Test with Hindi video
video_id = "t2_Q2BRzeEE"
print(f"Testing video: {video_id}")

# Get transcript
print("\n1. Getting transcript...")
try:
    api = YouTubeTranscriptApi()
    try:
        transcript_list = api.fetch(video_id, languages=['en'])
    except:
        transcript_list = api.fetch(video_id, languages=['hi'])
    
    transcript = " ".join([item.text for item in transcript_list])
    print(f"SUCCESS! Got {len(transcript)} characters")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

# Test Summary
print("\n2. Generating Summary...")
try:
    model = genai.GenerativeModel('gemini-1.5-flash-latest')
    prompt = f"Summarize this in 100 words:\n\n{transcript[:5000]}"
    response = model.generate_content(prompt)
    print(f"SUCCESS!\n{response.text[:200]}...")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

# Test Key Points
print("\n3. Generating Key Points...")
try:
    prompt2 = f"Extract 5 key points from this:\n\n{transcript[:5000]}\n\nFormat: • Point 1\n• Point 2"
    response2 = model.generate_content(prompt2)
    print(f"SUCCESS!\n{response2.text}")
except Exception as e:
    print(f"FAILED: {e}")
    exit(1)

# Test Quiz
print("\n4. Generating Quiz (5 questions)...")
try:
    prompt3 = f"Create 5 quiz questions from this transcript:\n\n{transcript[:5000]}\n\nFormat:\nQ1: [question]\nA) [option]\nB) [option]\nC) [option]\nD) [option]\nAnswer: [correct]"
    response3 = model.generate_content(prompt3)
    print(f"SUCCESS!\n{response3.text[:300]}...")
except Exception as e:
    print(f"FAILED: {e}")

print("\n" + "="*50)
print("ALL TESTS COMPLETED!")
