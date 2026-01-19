# 🍎 AI-Powered Nutrition Analyzer with LangChain

An intelligent nutrition label analyzer that uses **LangChain**, **OpenAI GPT**, and **OCR** to extract and analyze nutrition information from food product labels, providing personalized health recommendations through structured AI workflows.

## 🌟 Features

### Core Features
- 📸 **Image Upload** - Upload photos of nutrition labels
- 🔍 **OCR Text Extraction** - Uses Tesseract OCR to extract text from images
- 🔗 **LangChain Integration** - Structured AI workflows with prompt templates and chains
- 🤖 **AI-Powered Analysis** - OpenAI GPT-3.5 analyzes nutrition data intelligently
- 📊 **Health Classification** - Categorizes nutrients as Low/Moderate/High
- 💡 **Smart Recommendations** - Get actionable health advice

### Advanced Features (Powered by LangChain)
- 👤 **User Profiles** - Add age, weight, health goals, and medical conditions
- 🎯 **Personalized Insights** - AI tailors recommendations to your profile
- 🍽️ **Meal Suggestions** - Get creative meal ideas based on scanned products
- ⚖️ **Product Comparison** - Compare products with healthier alternatives
- 📊 **Structured Data Extraction** - Parse nutrition data into structured format using LangChain output parsers
- ✅ **Label Validation** - Automatically detects if uploaded image is a nutrition label
- 🎨 **Modern UI** - Beautiful, gradient-styled interface

## 🛠️ Technologies Used

- **Python 3.x**
- **LangChain** - AI workflow orchestration and prompt engineering
- **LangChain-OpenAI** - OpenAI integration for LangChain
- **OpenAI GPT-3.5** - Large Language Model for analysis
- **Streamlit** - Web interface
- **Tesseract OCR** - Text extraction
- **Pillow (PIL)** - Image processing
- **python-dotenv** - Environment variable management

## 📋 Prerequisites

1. **Python 3.8+** installed
2. **Tesseract OCR** installed
   - Windows: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
   - Install to: `C:\Program Files\Tesseract-OCR\`
3. **OpenAI API Key** - Get from [OpenAI Platform](https://platform.openai.com/)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   cd Gen-Ai
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the project root
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

5. **Verify Tesseract installation**
   - Ensure Tesseract is installed at: `C:\Program Files\Tesseract-OCR\tesseract.exe`
   - Or update the path in `ocr_utils.py`

## 🎮 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`

3. **Upload a nutrition label**
   - Click "Browse files" and select a clear photo of a nutrition label
   - Supported formats: JPG, PNG, JPEG

4. **(Optional) Set up your profile**
   - Use the sidebar to enter your age, weight, health goals, and conditions
   - Enable "Use profile for personalized analysis"

5. **Analyze**
   - Click "🧠 Analyze with AI" for nutrition analysis
   - Click "🍽️ Get Meal Suggestions" for meal ideas

## 📁 Project Structure

```
Gen-Ai/
│
├── app.py                    # Main Streamlit application
├── ai_analyzer.py            # OpenAI GPT integration
├── ocr_utils.py              # Tesseract OCR functions
├── nutrition_analyzer.py     # Rule-based nutrition parser (backup)
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (API keys)
├── .gitignore               # Git ignore file
└── README.md                # This file
```

## 🔒 Security

- ✅ API keys stored in `.env` file (not committed to Git)
- ✅ `.env` added to `.gitignore`
- ⚠️ Never commit API keys to version control
- 🔑 Rotate API keys if accidentally exposed

## 🎯 How It Works

1. **Image Upload** → User uploads nutrition label photo
2. **OCR Extraction** → Tesseract extracts text from image
3. **Validation** → System checks if text contains nutrition keywords
4. **AI Analysis** → OpenAI GPT analyzes nutrition data
5. **Personalization** → If user profile provided, AI tailors recommendations
6. **Display Results** → Shows analysis, insights, and recommendations

## 🧪 Example Use Cases

- ✅ Scan packaged food nutrition labels
- ✅ Analyze supplement facts
- ✅ Compare products for health goals
- ✅ Get personalized dietary advice
- ✅ Discover meal ideas based on products
- ✅ Track nutrition for diabetes/hypertension management

## 🐛 Troubleshooting

### OCR not working
- Ensure Tesseract is installed correctly
- Check the path in `ocr_utils.py` line 29
- Upload clear, well-lit images

### API errors
- Verify your OpenAI API key is valid
- Check you have credits in your OpenAI account
- Ensure `.env` file is in the project root

### Poor text extraction
- Use high-resolution images
- Ensure good lighting
- Avoid glare and shadows
- Keep label flat and in focus

## 📊 API Usage & Costs

- Uses **OpenAI GPT-3.5-turbo** model
- Approximate cost: $0.002 per analysis
- Free tier available for new OpenAI accounts
- Monitor usage at [OpenAI Platform](https://platform.openai.com/usage)

## 🚀 Future Enhancements

- [ ] Add database to store scan history
- [ ] Export reports as PDF
- [ ] Multi-language support
- [ ] Barcode scanning integration
- [ ] Nutrition comparison charts
- [ ] Mobile app version
- [ ] Batch processing multiple labels

## 👨‍💻 Author

Created as a Gen-AI project demonstrating:
- Computer Vision (OCR)
- Natural Language Processing (GPT)
- Full-stack development (Streamlit)
- API integration (OpenAI)

## 📄 License

This project is for educational purposes.

## 🙏 Acknowledgments

- OpenAI for GPT-3.5 API
- Tesseract OCR team
- Streamlit for the amazing framework

---

**⚡ Quick Start:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**🔑 Don't forget to add your OpenAI API key to `.env`!**
