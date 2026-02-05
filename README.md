# AI YouTube Learning Assistant - Setup Guide

## 🎓 Project Overview
This is an advanced AI-driven system that transforms YouTube educational videos into complete learning packages with:
- **Automatic Transcript Extraction**
- **AI-Generated Summaries**
- **Key Learning Points**
- **10 Quiz Questions** for self-assessment

---

## 🚀 Quick Start Guide

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Get Your Google Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### Step 3: Configure API Key
Open the `.env` file and replace `your_gemini_api_key_here` with your actual API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

---

## 📋 How to Use

1. **Enter YouTube URL**: Paste any educational YouTube video URL
2. **Click "Analyze Video"**: The AI will process the video
3. **Explore Results**:
   - 📝 **Summary Tab**: Comprehensive overview of the video
   - 🎯 **Key Points Tab**: Important learning points
   - 📋 **Quiz Tab**: 10 multiple-choice questions
   - 📄 **Transcript Tab**: Full video transcript

4. **Download Content**: Save summaries, key points, quiz, or transcript as text files

---

## 🎯 Features

### ✅ Automatic Transcript Extraction
- Extracts captions from any YouTube video with available transcripts
- Supports multiple languages

### ✅ AI-Powered Summary Generation
- Creates comprehensive 300-500 word summaries
- Uses Google Gemini Pro AI model
- Well-structured and academically oriented

### ✅ Key Learning Points
- Extracts 8-12 core concepts
- Focuses on critical information
- Perfect for quick revision

### ✅ Quiz Generation
- Generates exactly 10 multiple-choice questions
- 4 options per question (A, B, C, D)
- Covers different topics from the video
- Includes correct answers
- Great for self-assessment

### ✅ Interactive UI
- Beautiful, user-friendly interface
- Tabbed navigation
- Video preview
- Download options for all content
- Responsive design

---

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **AI Model**: Google Gemini Pro
- **Transcript API**: YouTube Transcript API
- **Language**: Python 3.8+

---

## 📦 Project Structure

```
Project-1/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # API key configuration
└── README.md             # This file
```

---

## 🔧 Troubleshooting

### "Could not extract transcript" error
- **Cause**: Video doesn't have captions/subtitles enabled
- **Solution**: Try a different video with captions

### "API Key error"
- **Cause**: Invalid or missing Gemini API key
- **Solution**: Check your `.env` file and ensure the API key is correct

### "Module not found" error
- **Cause**: Dependencies not installed
- **Solution**: Run `pip install -r requirements.txt`

---

## 🎓 Use Cases

- **Students**: Quick revision and understanding of complex topics
- **Educators**: Create study materials from video lectures
- **Self-Learners**: Assess understanding with auto-generated quizzes
- **Content Creators**: Analyze educational content structure

---

## 🌟 Example URLs to Try

You can test the application with any educational YouTube video. Here are some suggestions:
- Programming tutorials
- Science explanations
- Mathematics lessons
- History documentaries
- Language learning videos

**Note**: The video must have captions/transcripts enabled on YouTube.

---

## 🔐 Privacy & Security

- Your API key is stored locally in `.env` file
- Video transcripts are processed in real-time
- No data is stored permanently
- All processing happens through secure Google AI APIs

---

## 📝 Requirements

- Python 3.8 or higher
- Internet connection
- Google Gemini API key (free tier available)

---

## 💡 Tips for Best Results

1. Choose videos with clear audio and accurate captions
2. Educational videos work best (lectures, tutorials, explanations)
3. Longer videos (10+ minutes) provide more comprehensive results
4. English videos currently provide the best results

---

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Ensure all dependencies are installed correctly
3. Verify your API key is valid and properly configured
4. Check that the YouTube video has available transcripts

---

## 📜 License

This project is created for educational purposes.

---

## 🎉 Enjoy Learning!

Transform your YouTube learning experience with AI! 🚀📚

---

**Made with ❤️ for learners everywhere**
