# Genetic Algorithm-Based Prompt Optimizer

**Mini-project: Generative AI + Soft Computing**

A Python + Streamlit application that evolves structured prompts using a Genetic Algorithm (GA). It uses tournament selection, gene-wise crossover, mutation, and elitism to search for a prompt with a stronger instruction structure. An optional Ollama connection can send the evolved prompt to a local Large Language Model (LLM), and can optionally ask the LLM to judge the prompt.

> **Important interpretation:** The built-in fitness score is a transparent heuristic for prompt design (structure, role alignment, context grounding, reliability constraints, output format, quality checks, task specificity, and length balance). It is not a factual-accuracy score and does not prove that an LLM answer is correct. Live LLM execution is optional and requires a locally running Ollama model.

## Features

- Streamlit user interface for entering a task and selecting audience/context.
- Actual GA implementation with configurable population size, generations, and mutation rate.
- Structured prompt genes: role, context guidance, task, constraints, output format, and quality checks.
- Fitness breakdown and generation-wise chart.
- Download optimized prompt and experiment results as TXT/JSON.
- Optional local LLM generation and LLM-as-a-judge via Ollama.
- Automatic discovery of installed Ollama model tags; configured for Gemma 3:4B generation and Gemma 3:12B judging by default when available.
- Offline mode: optimization works without a model, API key, or internet connection.
- Unit tests for scoring, reproducibility, optimizer output, and input validation.

## Project structure

```text
GA_Prompt_Optimizer/
├── app.py                     # Streamlit application
├── src/
│   ├── __init__.py
│   ├── ga_optimizer.py         # GA, prompt genes, fitness function
│   └── ollama_client.py        # Optional Ollama integration
├── tests/
│   └── test_ga_optimizer.py   # Unit tests
├── docs/
│   ├── Project_Report.docx
│   └── Project_Presentation.pptx
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Quick start

For the shortest Windows setup, see [`QUICK_START.md`](QUICK_START.md) and double-click `START_APP.bat`. Viva explanations are collected in [`VIVA_QA.md`](VIVA_QA.md).

## Requirements

- Python 3.10 or newer
- pip
- A modern browser
- Optional: [Ollama](https://ollama.com/) with `gemma3:4b` and `gemma3:12b` installed locally

## Run on Windows

Open PowerShell in the project folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit will print a local URL (normally `http://localhost:8501`). Open it in your browser.

If PowerShell blocks virtual-environment activation, either use Command Prompt with `.venv\Scripts\activate.bat` or run the commands without activating the environment by using `.venv\Scripts\python.exe -m pip ...` and `.venv\Scripts\python.exe -m streamlit run app.py`.

## Optional Ollama setup

1. Install and open Ollama: <https://ollama.com/>.
2. Confirm your local models are installed:

   ```powershell
   ollama list
   ```

   For a new setup, install the models with:

   ```powershell
   ollama pull gemma3:4b
   ollama pull gemma3:12b
   ```

3. Make sure Ollama is running. The default endpoint is `http://localhost:11434`.
4. Start the app. It automatically detects installed model tags in the sidebar.
5. Recommended configuration: use **gemma3:4b** for answer generation (faster) and **gemma3:12b** for the optional LLM-as-a-judge evaluation. You may select either installed model for either role.
6. Run the Genetic Algorithm, then click **Generate answer using best prompt**. Expand the LLM-as-a-judge section to request a separate model-generated prompt score.

The genetic optimizer itself does not require Ollama. If Ollama is unavailable, the GA optimizer and charts still work in offline mode. Ollama runs locally; no hosted API key is required.

## How the Genetic Algorithm works

1. **Encoding:** A candidate prompt is represented as six genes: role, context guidance, task, constraints, output format, and quality checks.
2. **Initialization:** A population is created by selecting alternative instruction genes from predefined pools. The task text remains fixed across candidates.
3. **Fitness evaluation:** Each rendered prompt receives a 0-100 heuristic score based on its structure, actionability, specificity, reliability guidance, length balance, and clarity.
4. **Selection:** Tournament selection chooses parent prompts, favouring candidates with higher fitness.
5. **Crossover:** Gene-wise crossover combines instruction components from two parents.
6. **Mutation:** With the configured probability, a gene is replaced by another valid instruction variant. This maintains diversity.
7. **Elitism:** The strongest prompt(s) are copied to the next generation to preserve good candidates.
8. **Termination:** After the configured number of generations, the highest-scoring prompt is displayed.

## Run tests

```powershell
python -m pytest -q
```

Expected result: `4 passed`.

## Example task

`Explain cloud computing to a beginner with a practical example.`

The optimizer retains that task and evolves the surrounding instructions. The app shows the best prompt, heuristic fitness breakdown, and generation history. If Ollama is configured, the best prompt can be sent to a local model to generate an answer.

## Limitations

- The built-in evaluator scores prompt structure, not the semantic correctness of a generated response.
- The instruction gene pools are predefined; a larger corpus of task-specific genes could improve generality.
- Ollama model availability and response speed depend on the local machine. Gemma 3:12B may need more memory and can be slower than Gemma 3:4B.
- LLM-as-a-judge scores can be biased or inconsistent and should be treated as supplementary feedback.

## Future enhancements

- Add benchmark datasets and task-specific answer-quality metrics.
- Compare the optimized prompt with a baseline across multiple LLMs.
- Add semantic similarity, factuality, and latency/cost measurements.
- Learn new prompt genes from user feedback and successful runs.
- Add multi-objective optimization for quality, token usage, and response time.

## Academic integrity and customization

Before submission, replace the student/USN/college placeholders in the report and slides. Run the application on your own computer and capture genuine screenshots of your run. Be prepared to explain chromosome encoding, the fitness function, selection, crossover, mutation, elitism, and limitations. Do not describe offline heuristic scores as measured LLM accuracy. The LLM judge is an additional model-generated opinion, not ground truth.
