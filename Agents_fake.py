import os 
import requests
import json
from dotenv import load_dotenv

#----------Environment setup-------------------------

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

#---------------------Tool -------------------------------
def get_weather(city:str):

    fake_weather = {
        "Gottingen": "snowy",
        "Berlin"   : "Dont know",
        "Paris" : "probably sunny",
        "London": "rainy"
    }
    
    return fake_weather.get(city, "unknown")


#--------------------System Prompt-----------------------------
System_PROMPT = """

You are an assistant that can decide to call tools.

Available tool:
- get_weather(city: str) -> returns the weather for a city.

If the user asks about weather, respond ONLY in JSON like this:
{
  "tool_call": {
    "name": "get_weather",
    "arguments": {
      "city": "<city name>"
    }
  }
}

If no tool is needed, respond normally with text.

"""
#---------------------------- Chat Loop-----------------------------

history = [{"role" : "system" , "content": System_PROMPT}]

while True:
    # get the input
    user_input = input("Shoot man:")

    # check if user want to quit

    if user_input == 'quit':
        print('see yaaaaaaa')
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
    result = answer['choices'][0]['message']['content']



#------------------------------chat loop end------------------------------------------
    
#--------------------------Tool detection----------------------------------

    tool_call = None # initially we will begin by no tool is called by default.

    try:
        parsed = json.loads(result)
        if "tool_call" in parsed:
            tool_call = parsed["tool_call"] # it is for parsing the tool call from returned json file returend via LLM
    except json.JSONDecodeError:
        pass


#--------------------------------Tool Execution----------------------------

    if tool_call:
        tool_name = tool_call['name'] # extracting data for calling the fucnitno 
        arguments = tool_call['arguments'] # same thing as above

        if tool_name == "get_weather": # we need to make sure tool_name is not hallucinated by LLM
            city = arguments["city"]
            tool_result = get_weather(city)

            history.append({
                'role': "assistant",
                "content": f"[Tool get_weather result]: {tool_result}"   
                }, 
            )

            history.append({
                "role": "system",
                "content": "Once you ahve received the tool result. Now answer the user in normal text based on tool result"

            })

            payload = {

                "messages": history,
                "model" : "openai/gpt-oss-120b:fastest"
            }

            response = requests.post(API_URL,headers=headers, json = payload)

            if response.status_code !=200:
                print(response.text)

                continue


            final_answer = response.json()["choices"][0]['message']['content']
            history.append({"role" : "assistant", "content": final_answer})


            print("Assistant:", final_answer)
            print()

            continue

#-------------------------------Here if tool is not called-----------------------

    history.append({

        "role": "assistant",
        "content": result
    })

    print('Assistant:', result)
    print()
    




        


























 






