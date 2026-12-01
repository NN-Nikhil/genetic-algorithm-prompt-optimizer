from __future__ import annotations
import json
import pandas as pd
import streamlit as st

from src.ga_optimizer import optimize_prompt, score_prompt
from src.ollama_client import check_ollama, get_ollama_models, generate_with_ollama, judge_with_ollama

st.set_page_config(page_title="GA Prompt Optimizer", page_icon="🧬", layout="wide")
st.title("🧬 Genetic Algorithm-Based Prompt Optimizer")
st.caption("A mini-project combining Generative AI with Soft Computing through evolutionary prompt optimization.")

with st.sidebar:
    st.header("Optimizer settings")
    population_size = st.slider("Population size", 8, 40, 18, 2)
    generations = st.slider("Generations", 3, 30, 12)
    mutation_rate = st.slider("Mutation rate", 0.05, 0.80, 0.25, 0.05)
    seed = st.number_input("Random seed", min_value=0, max_value=999999, value=42)
    st.divider()
    st.subheader("Optional LLM integration")
    ollama_url = st.text_input("Ollama URL", "http://localhost:11434")
    available, model_status = check_ollama(ollama_url)
    installed_models = get_ollama_models(ollama_url) if available else []
    if available and installed_models:
        st.success("Ollama connected")
        st.caption("Installed: " + ", ".join(installed_models))
        generation_default = next((i for i, m in enumerate(installed_models) if m.startswith("gemma3:4b")), 0)
        judge_default = next((i for i, m in enumerate(installed_models) if m.startswith("gemma3:12b")), generation_default)
        ollama_model = st.selectbox("Generation model", installed_models, index=generation_default,
                                    help="Gemma 3:4b is usually faster for interactive answer generation.")
        judge_model = st.selectbox("Evaluation model", installed_models, index=judge_default,
                                  help="Gemma 3:12b can be used as a stronger independent prompt judge.")
    elif available:
        st.warning("Ollama is running, but no model is installed. Pull a model with ollama pull gemma3:4b.")
        ollama_model = "gemma3:4b"
        judge_model = "gemma3:12b"
    else:
        st.info("Ollama is not reachable. The genetic optimizer still works in offline mode.")
        ollama_model = "gemma3:4b"
        judge_model = "gemma3:12b"

st.markdown("### 1. Describe the task")
with st.form("optimizer_form"):
    task = st.text_area(
        "What should the AI do?",
        value="Explain the concept of cloud computing to a beginner with a practical example.",
        height=110,
        help="Be specific about the task. The optimizer will evolve the surrounding prompt instructions.",
    )
    audience = st.selectbox("Intended audience", ["Beginner", "College student", "Professional", "General audience"])
    extra_context = st.text_input("Optional context", "Use simple English and one real-world analogy")
    run = st.form_submit_button("🚀 Optimize prompt", use_container_width=True)

if run:
    if not task.strip():
        st.error("Please enter a task description.")
    else:
        full_task = f"{task.strip()}\nAudience: {audience}.\nAdditional context: {extra_context.strip() or 'None provided'}."
        with st.spinner("Evolving prompt population..."):
            result = optimize_prompt(
                full_task,
                population_size=int(population_size),
                generations=int(generations),
                mutation_rate=float(mutation_rate),
                seed=int(seed),
            )
        st.session_state["result"] = result
        st.session_state["task"] = full_task

result = st.session_state.get("result")
if result:
    st.markdown("---")
    st.markdown("### 2. Optimization results")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Best fitness", f"{result.best_fitness:.1f}/100")
    c2.metric("Baseline fitness", f"{result.baseline_fitness:.1f}/100")
    delta = result.best_fitness - result.baseline_fitness
    c3.metric("Fitness improvement", f"{delta:+.1f} points")
    c4.metric("Generations", result.generations)

    history_df = pd.DataFrame([vars(item) for item in result.history]).set_index("generation")
    st.line_chart(history_df[["best_fitness", "average_fitness"]])
    st.caption("Fitness is a transparent structural heuristic (0-100), not a factual-accuracy score. The same user task is retained while prompt instructions evolve.")

    prompt_text = result.best.render()
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("### 3. Best evolved prompt")
        st.code(prompt_text, language="text")
        st.download_button("⬇️ Download optimized prompt", prompt_text, file_name="optimized_prompt.txt", mime="text/plain")
    with right:
        st.markdown("### Fitness breakdown")
        _, components = score_prompt(prompt_text)
        breakdown = pd.DataFrame({"Criterion": list(components.keys()), "Score": list(components.values())}).set_index("Criterion")
        st.bar_chart(breakdown)
        st.markdown("**Genetic algorithm operations used**")
        st.write("- Selection: tournament selection")
        st.write("- Crossover: gene-wise exchange between two parents")
        st.write("- Mutation: random replacement of prompt instruction genes")
        st.write("- Elitism: best candidates carried to the next generation")

    st.markdown("### 4. Optional: generate an answer with Ollama")
    st.caption("This step calls your local LLM. It is optional; the optimizer itself works without a model or API key.")
    if st.button("Generate answer using best prompt", disabled=not (available and installed_models), use_container_width=True):
        with st.spinner(f"Sending optimized prompt to {ollama_model}..."):
            try:
                answer = generate_with_ollama(prompt_text, model=ollama_model, base_url=ollama_url)
                st.session_state["answer"] = answer
            except RuntimeError as exc:
                st.error(str(exc))
    if st.session_state.get("answer"):
        st.markdown("**LLM response**")
        st.write(st.session_state["answer"])
        st.download_button("⬇️ Download generated answer", st.session_state["answer"], file_name="llm_response.txt", mime="text/plain")

    if available and installed_models:
        with st.expander("Optional LLM-as-a-judge evaluation"):
            st.write("The selected local model independently rates the evolved prompt. Use Gemma 3:12b for judging when available. This assessment is advisory, not ground truth.")
            if st.button("Evaluate best prompt with LLM judge"):
                with st.spinner(f"Asking {judge_model} to judge the prompt..."):
                    try:
                        judge_score, judge_reason = judge_with_ollama(prompt_text, model=judge_model, base_url=ollama_url)
                        st.metric("LLM judge score", f"{judge_score:.1f}/100")
                        st.write(judge_reason)
                    except RuntimeError as exc:
                        st.error(str(exc))

    payload = {
        "task": st.session_state.get("task", ""),
        "best_prompt": prompt_text,
        "best_fitness": result.best_fitness,
        "baseline_fitness": result.baseline_fitness,
        "settings": {"population_size": result.population_size, "generations": result.generations, "mutation_rate": result.mutation_rate},
        "history": [vars(item) for item in result.history],
        "fitness_breakdown": components,
    }
    st.download_button("⬇️ Download experiment results (JSON)", json.dumps(payload, indent=2), file_name="optimization_results.json", mime="application/json")

st.markdown("---")
st.markdown("**Project note:** The built-in fitness function evaluates prompt design properties such as task structure, specificity, actionability, reliability instructions, and length balance. For stronger empirical evaluation, run the same benchmark tasks through a configured LLM and compare the resulting answers using a separate quality rubric.")
