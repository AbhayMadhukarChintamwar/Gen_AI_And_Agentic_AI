import torch
import os
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from transformers import AutoTokenizer, AutoModelForCausalLM


import os

API_KEY = os.getenv("API_KEY")
model_name = 'gpt2' # or any other variant

tokenizer =  AutoTokenizer.from_pretrained(model_name,cache_dir ='./LLM_Server',token = os.getenv('HF_TOKEN'))
model = AutoModelForCausalLM.from_pretrained(model_name, cache_dir = './LLM_Server', token = os.getenv('HF_TOKEN'))

app = FastAPI()

class RequestData(BaseModel):
    prompt : str
    max_length: int = 20


@app.post('/generate')
async def generate_text(data:RequestData):
    inputs = tokenizer(data.prompt, return_tensor = 'pt')  #.to('cuda)
    with torch.no_grad(): 
        outputs = model.generate(**inputs, max_length = data.max_length)

    result = tokenizer.decode(outputs[0], skip_special_tokens  = True)
    print(result)
    return {'generated_text': result}

@app.get('/')
async def root():
    return {'message':'hello World'}

@app.post('/geminiask')
async def generate_ans(data:RequestData):
    client = genai.Client(api_key = API_KEY)

    response = client.models.generate_content(
        model = 'gemini-2.5-flash',
        contents = data.prompt
    )
    return response.text 