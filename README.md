# Boot.dev Make your own AI Agent walkthrough.

 - initially used Gemini tool calling, but since gemini and its tool-calling library is a bit of a dumpster fire these days (and limits not particularly generous), switched to OpenRouter for the models and OpenAI tool calling convention.

 - currently has a 'sample' project called Calculator. 
 - current tool calling functions are:
    - get_file_content
    - get_files_info
    - write_file
    - run_python_file