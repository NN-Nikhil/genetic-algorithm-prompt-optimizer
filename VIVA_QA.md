# Mini-Project Viva Preparation

## 1. What is the objective of this project?
The objective is to automatically improve the structure of a natural-language prompt by applying a Genetic Algorithm, then optionally send the evolved prompt to a Generative AI model through Ollama.

## 2. Why did you combine Generative AI and Soft Computing?
Generative AI uses prompts to guide a Large Language Model. Finding a suitable prompt can involve trial and error. A Genetic Algorithm, which is an evolutionary Soft Computing technique, can search combinations of prompt instructions and select candidates with higher fitness scores.

## 3. What is a Genetic Algorithm?
A Genetic Algorithm is an optimization method inspired by natural selection. It maintains a population of candidate solutions and improves them through fitness evaluation, selection, crossover, mutation, and elitism.

## 4. How is a prompt represented in this project?
A candidate prompt is a chromosome with six genes: role, context guidance, task, constraints, output format, and quality checks. The task gene remains fixed so every candidate is optimized for the same user request. The other instruction genes evolve.

## 5. What is the fitness function?
The fitness function assigns a score from 0 to 100 based on the presence and quality of prompt sections, role alignment, context grounding, reliability constraints, output format, quality checks, task specificity, and length balance. It is an explainable heuristic, not a measure of factual accuracy.

## 6. Explain selection, crossover, mutation, and elitism.
- **Selection:** tournament selection picks parent prompts from a randomly sampled group, favouring higher fitness.
- **Crossover:** gene-wise crossover combines instruction components from two parent prompts.
- **Mutation:** selected genes are replaced with alternative instructions to maintain diversity.
- **Elitism:** the highest-scoring candidate is carried into the next generation unchanged.

## 7. Why use Gemma 3 through Ollama?
Ollama provides a local interface for running an LLM without calling a hosted API. In this demonstration, Gemma 3:4B is selected for faster response generation, while Gemma 3:12B can be selected for a separate LLM-as-a-judge assessment.

## 8. Does a higher heuristic fitness score prove that the generated answer is more correct?
No. It only indicates that the prompt meets more of the structural criteria in the implemented fitness function. Answer quality must be evaluated separately on benchmark tasks using a consistent rubric.

## 9. What are the limitations?
The gene pool is predefined, the heuristic may favour certain prompt patterns, LLM-as-a-judge output can be biased, and the prototype has not been validated on a large benchmark. The task-specific answer quality is not optimized directly by the current GA fitness function.

## 10. What improvements can be added in future?
The system can use benchmark datasets, compare baseline and evolved answers across multiple models, include answer quality and factuality in fitness, optimize token cost and latency, and learn new prompt genes from user feedback.

## 30-second project explanation
This project combines Generative AI and Soft Computing to optimize prompts automatically. A prompt is encoded as a chromosome containing role, context, task, constraints, output format, and quality-check instructions. The Genetic Algorithm initializes a population, evaluates each prompt using a fitness function, and applies tournament selection, crossover, mutation, and elitism across generations. The Streamlit interface displays the best evolved prompt and its fitness history. The optimized prompt can then be sent to a local Gemma model through Ollama. The built-in fitness score measures prompt structure, while actual answer quality requires a separate evaluation.
