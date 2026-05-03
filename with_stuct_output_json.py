from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint 
from langchain.prompts import PromptTemplate
from pydantic import BaseModel , Field
from typing import Optional, Literal
from dotenv import load_dotenv
import json
import re

load_dotenv()
## all model of hugging face which support this json method 


json_Review = {
    "title" : "review of product",
    "review" : "product is good",
    "properties" : {
        'type_theam' : {
            "type" : "array",
            "items" : {
                "type" : "string"
            }
        },
        "summary" : {
            "type" : "string",
            "min_length" : 10
        },
        "sentiment" : {
            "type" : "string",
            "enum" : ["positive", "negative", "neutral"]
        },
        "pros" : {
            "type" : "array",
            "items" : {
                "type" : "string"
            }
        },
        "cons" : {
            "type" : "array",
            "items" : {
                "type" : "string"
            }
        },
        "rating" : {
            "type" : "number",
            "minimum" : 0,
            "maximum" : 5
        }
    },
    "required" : ["key_theam", "summary", "sentiment", "rating"]
}
    

llm = HuggingFaceEndpoint(
    repo_id = "Qwen/Qwen2.5-7B-Instruct",
    task = "text-generation",
    temperature = 0.1,
    max_new_tokens = 512,
    repetition_penalty = 1.03,
    return_full_text = False,
)

model = ChatHuggingFace(llm = llm)

stru_model = model.with_structured_output(json_Review)

result = stru_model.invoke("""  
    here is detailed review and qulity of oneplus 11R smartphone, 
    the camera quality is amazing, 
    the battery life is also very good, 
    the display is also very good, 
    the performance is also very good, 
    the overall experience is very good.
    quality is amazing
    5500mah battery 
    100w fast charging
    price is 40000
    8 gb ram and 128 gb storage

""")

print(result["summary"])
print(result["sentiment"])
print(result["pros"])
print(result["cons"])
print(result["rating"])