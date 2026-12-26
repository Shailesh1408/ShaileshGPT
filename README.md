How to run Shailesh GPT 

1. Create new GIT repo on GitHub.

2. Clone the Git repo to Local -
Bash 
 Git Clone https://github.com/Shailesh1408/ShaileshGPT.git

 3. Create Virtual Enviornment

uv venv

4. Activate the vIrtual Env 
.venv\Scripts\activate

5. Install the requirement using reuirment.txt file (We did not execute uv init , so pyproject.toml file didn't created)
uv pip install -r requirement.txt


6. Run the application
python app.py

