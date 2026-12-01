# Quick Start and Submission Checklist

## 1. Run the project on Windows

1. Extract the ZIP file to a normal folder (not inside a ZIP preview).
2. Ensure Ollama is open. Open PowerShell in the extracted `GA_Prompt_Optimizer` folder.
3. Check the installed local models:

   ```powershell
   ollama list
   ```

   The project is configured to select `gemma3:4b` for generation and `gemma3:12b` for judging when both are installed.

4. Double-click `START_APP.bat`. The first run creates a Python virtual environment and installs dependencies. It then starts Streamlit.
5. Open the local Streamlit address printed in the terminal, normally `http://localhost:8501`.

Alternative manual setup:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## 2. Demonstrate the application

1. Enter a task, for example: `Explain cloud computing to a beginner with a practical example.`
2. Keep the default Genetic Algorithm settings initially: population 18, generations 12, mutation rate 0.25, seed 42.
3. Select the intended audience and add context, then click **Optimize prompt**.
4. Show the fitness metrics, generation chart, fitness breakdown, and best evolved prompt.
5. Click **Generate answer using best prompt**. Use `gemma3:4b` for a faster response.
6. Expand **Optional LLM-as-a-judge evaluation** and click its evaluation button. Use `gemma3:12b` as the independent judge.
7. Download the optimized prompt and experiment JSON if needed.

Important: the built-in GA fitness is a heuristic score for prompt structure. It is not answer accuracy. The LLM judge is a model-generated opinion, not ground truth.

## 3. Verify the project

Double-click `RUN_TESTS.bat`, or run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Expected result: `4 passed`.

## 4. Personalize the academic documents

Before submitting, open these files and replace the blank student details:

- `docs/Project_Report.docx` - student name, USN/roll number, college/institution.
- `docs/Project_Presentation.pptx` - student name and USN on the title slide.

Use the PDF report for a fixed-layout copy. Capture your own screenshots of the running application and add them to the report or presentation if your HOD expects implementation evidence. Do not claim that a screenshot or LLM score was produced unless you actually ran it.

## 5. Publish the public GitHub repository

1. Sign in to GitHub and create a **new empty repository** named `genetic-algorithm-prompt-optimizer`.
2. Set repository visibility to **Public**. Do not initialize it with a README, license, or `.gitignore` because those are already in this project folder.
3. Open PowerShell in the project folder and run the commands below, replacing `<YOUR_GITHUB_USERNAME>` with your account username:

```powershell
git init
git add .
git commit -m "Initial commit: Genetic Algorithm Prompt Optimizer"
git branch -M main
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/genetic-algorithm-prompt-optimizer.git
git push -u origin main
```

4. Open the repository page in a browser and confirm the files are visible and the repository is Public.
5. Copy the repository URL and share it with your HOD.

If Git asks you to authenticate, complete GitHub's browser sign-in flow. Never commit passwords, access tokens, private keys, or `.env` files.
