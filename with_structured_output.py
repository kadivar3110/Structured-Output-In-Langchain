from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint 
from langchain.prompts import PromptTemplate
from pydantic import BaseModel , Field
from typing import Optional, Literal
from dotenv import load_dotenv
load_dotenv()

#from typing import TypedDict, Annotated, Optional

#class Review(TypedDict):
#    type_theam : Annotated[list[str], "Type of the review"]
#    summary : Annotated[str, "summary of the review"]
#    sentiment : Annotated[str, "sentiment of the review, either positive, negative or neutral"]
#    pros : Annotated[Optional[list[str]], "List of pros of the review"]
#    cons : Annotated[Optional[list[str]], "List of cons of the review"]
#    rating : Annotated[Optional[int], "rating of the review out of 5"]

class Review(BaseModel):
    type_theam : list[str]
    summary : str = Field(min_length=10, description="Summary of the review must be atlest 10 letters")
    sentiment : Literal['positive', 'negative', 'neutral'] = Field(default= None, discription="""
        Sentiment of the review, 
        either positive, negative or neutral
    """)
    pros : Optional[list[str]] = None
    cons : Optional[list[str]] = None
    rating : Optional[float] = Field(ge=0, le=5, description="Rating of the review")
    


llm = HuggingFaceEndpoint(
    repo_id = "Qwen/Qwen2.5-7B-Instruct",# openai/gpt-oss-120b , google/flan-t5-xl 
    ## this model support with_structured_output() method 
    ## many of hugging face model not support this method 
    
    task = "text-generation",
    temperature = 0.1,
    max_new_tokens = 512,
    repetition_penalty = 1.03,
    return_full_text = False,
)

model = ChatHuggingFace(llm = llm)
stru_model = model.with_structured_output(Review)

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
dict_result = result.dict()

print(dict_result["summary"])
print(dict_result["sentiment"])
print(dict_result["type_theam"])
print(dict_result["pros"])
print(result["cons"])
print(result["rating"])