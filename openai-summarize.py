# AI TEXT SUMMARIZER
import os
from obtain_key import getkey
from openai import OpenAI

key=getkey('OPENAI_API_KEY')

client=OpenAI(api_key=key)


def summarize(data):    
    response=client.chat.completions.create(
    model='gpt-5.4',
    messages=[
        {"role":"system","content":"You are a summarization assistant"},
        {"role":"user","content":f"summarize this text in 2 lines:\n{data}"}
    ]
    )
    return response.choices[0].message.content

text='''
Artificial intelligence (AI) is the capability of computational systems to perform tasks typically associated with human intelligence, such as learning, reasoning, problem-solving, perception, and decision-making. It is a field of research in engineering, mathematics, and computer science that develops and studies methods and software that enable machines to perceive their environment and use learning and intelligence to take actions that maximize their chances of achieving defined goals.[1]

High-profile applications of AI include advanced web search engines, chatbots, virtual assistants, autonomous vehicles, and play and analysis in strategy games (e.g., chess and Go). Since the 2020s, generative AI has become widely available to generate images, audio, and videos from text prompts.
'''

print(summarize(text))
