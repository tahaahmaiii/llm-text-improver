from enum import Enum
from pydantic import BaseModel, Field
 
 
class ActionType(str, Enum):
    summarize = "summarize"
    rewrite = "rewrite"
    grammar_correction = "grammar_correction"
 
 
class TextRequest(BaseModel):
    text: str = Field(..., min_length=1, description="The text to be processed")
 
 
class TextResponse(BaseModel):
    action: ActionType
    original_text: str
    result: str
 
 
class AllTasksResponse(BaseModel):
    original_text: str
    summarize: str
    rewrite: str
    grammar_correction: str
 