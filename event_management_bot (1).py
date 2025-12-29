#!/usr/bin/env python
# coding: utf-8

# In[ ]:



# In[ ]:


import base64
import os
from google import genai
from google.genai import types


# In[ ]:


def generate():
    client = genai.Client(
        api_key="AIzaSyDOAhHqgRhoDg-zYSXow_aMNIyblUQH8po",
    )

    model = "gemini-3-flash-preview"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""INSERT_INPUT_HERE"""),
            ],
        ),
    ]
    tools = [
        types.Tool(googleSearch=types.GoogleSearch(
        )),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",
        ),
        tools=tools,
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")


# In[ ]:


#
#if __name__ == "__main__":
 #      generate()


# In[ ]:



# In[ ]:


import streamlit as st
# Instead of 'from google import genai', try this:
import google.genai as genai
from google.genai import types

# In[ ]:


client = genai.Client(api_key="AIzaSyDOAhHqgRhoDg-zYSXow_aMNIyblUQH8po")
st.title("Event Management Planning & Operations Explainer Bot")
query = st.text_input('Ask a question:')
if st.button('Ask'):
    contents = [
        types.Content(
            role = "user",
            parts = [types.Part.from_text(text=query)]
        )
    ]
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = contents
    )
    st.write(response.text)



