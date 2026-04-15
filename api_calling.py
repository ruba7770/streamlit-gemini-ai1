from google import genai
from dotenv import load_dotenv
import os,io
from gtts import gTTS
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# initializing client
client = genai.Client(api_key=api_key)
prompt = """Summarize the picture is the note formet at max 100 words,make sure add to 
necessary markdown to differentiate different section"""

# Note genarator
def note_genarator(images):
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents= [images,prompt]
       

    )
    return response.text
def audio_transcription(text):
    speech = gTTS(text,lang='en',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    #speech.save("welcome.mp3")
    return audio_buffer

def quiz_genarator(images,difficulty):
    prompt = f"Genarated 3 Quizes Based on {difficulty}.Make sure to add to markdown differentiate the options"
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents= [images,prompt]
       

    )
    return response.text


