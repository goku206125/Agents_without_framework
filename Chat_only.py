import os 
import requests
import json
from dotenv import load_dotenv


# the folder where our main file lives
# os.path.abspath , this will convert the path to absolute
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
env_path = os.path.join(BASE_DIR, ".env")  # env path


load_dotenv(dotenv_path=env_path) # loading the api key

hf_api_key = os.getenv("HF_TOKEN")

if not hf_api_key:
    raise RuntimeError (" key is not here dude")

API_URL = "https://router.huggingface.co/v1/chat/completions"
headers = {"Authorization": f"Bearer {hf_api_key}"}



# The chat loop 

history = [] # we will use it to save the history of our conversation


while True:
    # get the input
    user_input = input("Shoot man:")

    # check if user want to quit

    if user_input == 'quit':
        print('see yaaaaaaa man')
        break

    history.append({'role':'user' , "content" : user_input})

    # now create the payload

    payload = {
        "messages" : history,
        "model": "openai/gpt-oss-120b:fastest"
    }

    # sending the response code

    response = requests.post(API_URL, headers= headers, json = payload)


     # check the response code
    if response.status_code != 200:
        print(response.text)
        continue

    # now extracting the answers and formatting it

    answer = response.json()

# this is for details about the promt
#print(json.dumps(answer, indent=2)) # for all the details like toekn amount and everythign

    result = answer['choices'][0]['message']['content']

    history.append({"role":"assistant", "content": result})
    
    print("Assistant :",result)
    print() # just an emplty line for good space




def get_weather(city:str):

    fake_weather = {
        "Gottingen": "snowy",
        "Berlin"   : "Dont know",
        "Paris" : "probably sunny",
        "London": "rainy"
    }
    
    return fake_weather.get(city, "unknown")





















 






