# Pitch Visualizer

A Flask-based web application that transforms text stories into visual storyboards by generating AI-powered images for each segment of the narrative.

## Features

- **Text Segmentation**: Automatically breaks down input text into meaningful sentences using spaCy NLP.
- **Prompt Enhancement**: Enhances each text segment with artistic styles and details for better image generation.
- **AI Image Generation**: Uses Stable Diffusion (via Hugging Face Diffusers) to create unique images for each scene.
- **Storyboard Display**: Presents the generated images alongside the original text and enhanced prompts.
- **Style Selection**: Choose from multiple artistic styles (Cinematic, Photorealistic, Anime).

## Project Structure

```
pitch-visualizer/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── services/
│   ├── image_generator.py # AI image generation using Stable Diffusion
│   ├── prompt_engineer.py # Text prompt enhancement
│   └── segmentation.py    # Text segmentation using spaCy
├── static/
│   └── styles.css        # CSS styles (currently empty)
└── templates/
    ├── index.html        # Main input form
    └── storyboard.html   # Storyboard display
```

## Installation

1. **Clone or download the repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install additional required packages**:
   ```bash
   pip install torch diffusers
   pip install transformers
   ```

4. **Download spaCy language model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Set up environment variables**:
   Create a `.env` file in the root directory with:
   ```
   HF_API_KEY=your_hugging_face_api_key_here
   ```
   Get your API key from [Hugging Face](https://huggingface.co/settings/tokens).

## Usage

1. **Run the application**:
   ```bash
   python app.py
   ```

2. **Open your browser** and go to `http://127.0.0.1:5000/`

3. **Enter your story text** in the textarea and select a style.

4. **Click "Generate Storyboard"** to create visual representations of your story.

## How It Works

1. **Input Processing**: User submits text and selects an artistic style.
2. **Text Segmentation**: The text is broken into sentences (limited to first 5).
3. **Prompt Enhancement**: Each sentence is enhanced with style descriptions and artistic details.
4. **Image Generation**: Stable Diffusion generates an image for each enhanced prompt.
5. **Storyboard Creation**: Images are displayed alongside original text and prompts.

## Dependencies

- **Flask**: Web framework
- **spaCy**: Natural language processing for text segmentation
- **python-dotenv**: Environment variable management
- **requests**: HTTP requests (used by diffusers)
- **torch**: PyTorch for machine learning
- **diffusers**: Hugging Face library for Stable Diffusion
- **transformers**: Required by diffusers

## Configuration

Edit `config.py` to modify:
- Default artistic style
- API keys and other settings

## Notes

- The application uses Stable Diffusion v1-5 model, which requires significant computational resources.
- Images are generated on CPU by default. For GPU acceleration, change `"cpu"` to `"cuda"` in `image_generator.py` (requires CUDA-compatible GPU).
- Generated images are saved in the `static/` directory.
- The app is set to debug mode for development.

