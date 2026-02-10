# 🎓 AI YouTube Learning Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Transform any YouTube educational video into a complete learning package with AI-powered summaries, key points, and quizzes!

![AI YouTube Learning Assistant](https://img.shields.io/badge/AI-Powered-brightgreen)

## ✨ Features

- 🎥 **Automatic Transcript Extraction** - Extract captions from any YouTube video
- 📝 **AI-Generated Summaries** - Get comprehensive 300-500 word summaries
- 🎯 **Key Learning Points** - 8-12 important takeaways highlighted
- 📋 **10 Quiz Questions** - Multiple-choice questions with answers for self-assessment
- 🌐 **Multi-Language Support** - Works with both English and Hindi videos
- 🎨 **Beautiful UI** - Modern, gradient-based design with smooth animations
- 💾 **Download Options** - Save all content as text files

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API Key (Free)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ai-youtube-learning-assistant.git
cd ai-youtube-learning-assistant
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Get your FREE Gemini API Key**
   - Visit: https://aistudio.google.com/app/apikey
   - Sign in with Google account
   - Click "Create API Key"
   - Copy the key

4. **Configure API Key**
   - Open `.env` file
   - Replace `your_gemini_api_key_here` with your actual key:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

5. **Run the app**
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## 📖 Usage

1. Enter a YouTube video URL in the input field
2. Click "Analyze Video" button
3. Wait for AI to process (few seconds)
4. Get instant results:
   - **Summary Tab**: Comprehensive overview
   - **Key Points Tab**: Important concepts
   - **Quiz Tab**: 10 questions for self-assessment
   - **Transcript Tab**: Full video text

5. Download any content for offline use

## 🎯 Example Videos to Try

- Python Tutorial: `https://www.youtube.com/watch?v=kqtD5dpn9C8`
- Science Video: `https://www.youtube.com/watch?v=yaqe1qesQ8c`
- Any TED Talk or Khan Academy video

**Note:** Video must have captions/subtitles enabled on YouTube

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **AI Model**: Google Gemini (gemini-1.5-flash-latest)
- **Transcript API**: YouTube Transcript API
- **Language**: Python 3.8+

## 📁 Project Structure

```
ai-youtube-learning-assistant/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env                        # API key configuration
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── SETUP_INSTRUCTIONS.txt     # Detailed setup guide
└── QUICKSTART.txt            # Quick reference
```

## 🎨 Features Showcase

### Beautiful Modern UI
- Gradient colors and smooth animations
- Hover effects on cards
- Responsive design
- Professional typography

### Smart AI Processing
- Context-aware summarization
- Intelligent key point extraction
- Quiz questions based on actual content
- Support for multiple languages

## 🔒 Privacy & Security

- API key stored locally in `.env` file
- No data stored permanently
- All processing happens in real-time
- Secure Google AI APIs

## 🐛 Troubleshooting

### "Could not extract transcript"
- **Cause**: Video doesn't have captions
- **Solution**: Choose a video with captions enabled (look for CC button)

### "API Key error"
- **Cause**: Invalid or missing API key
- **Solution**: Check `.env` file and verify your key

### "Quota exceeded"
- **Cause**: Daily free tier limit reached
- **Solution**: Wait for quota reset (midnight) or use different Google account

## 📝 Requirements

```
streamlit
youtube-transcript-api
google-generativeai
python-dotenv
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created with ❤️ for learners everywhere

## 🙏 Acknowledgments

- Google Gemini AI for powerful language models
- YouTube Transcript API for transcript extraction
- Streamlit for amazing web framework
- All contributors and users

## 🌟 Star this repo if you find it helpful!

---

**Made with ❤️ for students and lifelong learners** 🎓✨
