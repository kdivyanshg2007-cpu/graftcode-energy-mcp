GraftCode Energy Price Calculator



Project Overview



This project is a Python-based MCP server built using GraftCode Gateway.



It provides tools to retrieve an energy price and calculate an electricity bill based on energy consumption.



Technologies Used



\- Python

\- GraftCode Gateway

\- Docker

\- Model Context Protocol (MCP)



Available Tools



1\. get\_price()



Returns a randomly generated energy price.



2\. calculate\_bill(kwh\_used)



Calculates the electricity bill using the energy consumption in kWh.



Project Structure



\- "energy\_price\_calculator.py" - Python backend module

\- "Dockerfile" - Docker configuration

\- "pyproject.toml" - Project metadata

\- ".gitignore" - Excludes private and unnecessary files



How to Run



Build the Docker image:



docker build -t py-ai-backend:test .



Run the Gateway:



docker run -d -p 80:80 --name graftcode\_mcp\_demo\_py py-ai-backend:test



Open GraftCode Vision:



http://localhost:80



MCP Integration



The project exposes Python methods through GraftCode Gateway as MCP tools so an MCP-compatible AI client can discover and call them.



Security



Private environment files such as ".env" are excluded from Git using ".gitignore".

