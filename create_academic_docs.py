from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
DOCS.mkdir(exist_ok=True)

# ---------- DOCX REPORT ----------
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.72)
sec.bottom_margin = Inches(0.72)
sec.left_margin = Inches(0.85)
sec.right_margin = Inches(0.85)

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos')
styles['Normal'].font.size = Pt(10.3)
styles['Normal'].font.color.rgb = RGBColor(45, 55, 70)
styles['Normal'].paragraph_format.space_after = Pt(5)
styles['Normal'].paragraph_format.line_spacing = 1.08
for name, size, color in [('Title', 28, '102A43'), ('Heading 1', 19, '102A43'), ('Heading 2', 13, '2364AA'), ('Heading 3', 11, '2364AA')]:
    st = styles[name]
    st.font.name = 'Aptos Display' if name in ('Title','Heading 1') else 'Aptos'
    st._element.rPr.rFonts.set(qn('w:eastAsia'), st.font.name)
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.space_before = Pt(8)
    st.paragraph_format.space_after = Pt(5)

# Header/footer
header = sec.header.paragraphs[0]
header.text = 'GENETIC ALGORITHM-BASED PROMPT OPTIMIZER  |  MINI PROJECT'
header.style = styles['Caption']
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in header.runs:
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(110, 125, 140)
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer.add_run('Generative AI + Soft Computing  |  Page ')
run.font.size = Pt(8)
run.font.color.rgb = RGBColor(110,125,140)
fld = OxmlElement('w:fldSimple')
fld.set(qn('w:instr'), 'PAGE')
footer._p.append(fld)

# Helpers
def shade(cell, fill='EAF1F8'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tcPr.append(shd)

def set_cell_text(cell, text, bold=False, color=None, size=9.2):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(str(text))
    r.bold = bold
    r.font.name = 'Aptos'
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def add_bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(2)
    p.add_run(text)
    return p

def add_number(text):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.space_after = Pt(2)
    p.add_run(text)
    return p

def add_callout(label, text):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.cell(0,0)
    shade(cell, 'EEF5FB')
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    rr = p.add_run(label + ': ')
    rr.bold = True
    rr.font.color.rgb = RGBColor(35,100,170)
    p.add_run(text)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)

# Cover
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(75)
r = p.add_run('MINI PROJECT REPORT')
r.bold = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor(35,100,170)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(22)
r = p.add_run('GENETIC ALGORITHM-BASED\nPROMPT OPTIMIZER')
r.bold = True; r.font.size = Pt(28); r.font.color.rgb = RGBColor(16,42,67)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(12)
r = p.add_run('A Soft Computing Approach to Improving Instructions for Generative AI')
r.italic = True; r.font.size = Pt(13); r.font.color.rgb = RGBColor(90,105,120)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(48)
r = p.add_run('Submitted by') ; r.bold=True; r.font.size=Pt(11)
for line in ['Student Name: ______________________________', 'USN / Roll Number: __________________________', 'Department: Computer Science and Engineering', 'College / Institution: _________________________']:
    p = doc.add_paragraph(line); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(4)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(20)
p.add_run('Submitted to\n').bold = True
p.add_run('Head of the Department / Project Guide\n')
p.add_run('Academic Year 2026-2027')
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(30)
r=p.add_run('Department of Computer Science and Engineering'); r.bold=True; r.font.color.rgb=RGBColor(35,100,170)

# Abstract page
doc.add_page_break()
doc.add_heading('ABSTRACT', level=1)
doc.add_paragraph(
    'Generative Artificial Intelligence systems can produce fluent responses, but the usefulness of those responses depends heavily on how a task is expressed in the prompt. Writing a clear prompt often requires specifying a role, context, task, constraints, output structure, and quality expectations. This mini-project presents a Genetic Algorithm-Based Prompt Optimizer that searches for a stronger structured prompt by evolving instruction components.'
)
doc.add_paragraph(
    'Each candidate prompt is encoded as a chromosome containing six genes: role, context guidance, task, constraints, output format, and quality checks. A population of candidate prompts is initialized and evaluated using a transparent heuristic fitness function. Tournament selection favours higher-scoring candidates; gene-wise crossover recombines instruction components; mutation introduces alternative components; and elitism preserves high-fitness candidates. The best evolved prompt is displayed in a Streamlit interface with fitness history and a criterion-wise breakdown.'
)
doc.add_paragraph(
    'The application also provides integration with Ollama to send the evolved prompt to a local Large Language Model (LLM). In the demonstration configuration, Gemma 3:4B is used for response generation and Gemma 3:12B can be selected as an independent prompt judge when both models are installed. The optimizer can also run in offline mode without an API key or model. The current fitness function evaluates prompt structure and clarity; it does not directly measure factual correctness or guarantee improved LLM answer quality. This limitation is stated explicitly and motivates future work using benchmark tasks and outcome-based evaluation.'
)
p=doc.add_paragraph(); p.add_run('Keywords: ').bold=True; p.add_run('Generative AI, Soft Computing, Genetic Algorithm, Prompt Engineering, Fitness Function, Large Language Model, Ollama, Streamlit.')

doc.add_heading('CONTENTS', level=1)
for item in [
    '1. Introduction and Problem Definition',
    '2. Background and Theoretical Foundation',
    '3. Proposed System and Methodology',
    '4. System Implementation',
    '5. Testing and Experimental Results',
    '6. Limitations, Future Scope and Conclusion',
    'References'
]: add_bullet(item)

# 1
doc.add_heading('1. INTRODUCTION AND PROBLEM DEFINITION', level=1)
doc.add_heading('1.1 Introduction', level=2)
doc.add_paragraph('Generative AI refers to models that generate new content such as text, code, summaries, and explanations from user instructions. Large Language Models interpret natural-language prompts and generate responses based on patterns learned during training. A prompt that omits context, constraints, or a desired output format can lead to vague or inconsistent results.')
doc.add_paragraph('Prompt engineering is the practice of designing and refining instructions to guide a model toward a useful response. Manual prompt refinement can be time-consuming because the user must repeatedly rewrite instructions and compare outputs. Soft Computing provides approximate optimization techniques that can search a large space of possible solutions where a single exact formula is difficult to define.')
doc.add_heading('1.2 Problem statement', level=2)
doc.add_paragraph('To design and implement a software tool that automatically evolves structured prompt instructions using a Genetic Algorithm, evaluates candidate prompts using an explainable fitness function, and optionally connects the best prompt to a Generative AI model for response generation.')
doc.add_heading('1.3 Objectives', level=2)
for x in [
    'Represent a prompt as a set of independently changeable instruction components (genes).',
    'Implement population initialization, fitness evaluation, tournament selection, crossover, mutation, and elitism.',
    'Provide a configurable interface to observe the optimization process and compare baseline and evolved prompt scores.',
    'Support optional local LLM execution through Ollama while preserving offline functionality.',
    'Create a modular, testable implementation with clear limitations and scope for further evaluation.'
]: add_bullet(x)
doc.add_heading('1.4 Scope', level=2)
doc.add_paragraph('The project focuses on prompt-structure optimization for general text tasks. It uses predefined gene pools and a heuristic score to make the search process transparent and reproducible. It is a prototype intended for academic demonstration rather than a production prompt-management platform. Model-based evaluation is optional and depends on the availability of a local Ollama model. The demonstration setup supports Gemma 3:4B and Gemma 3:12B, with automatic discovery of installed model tags.')
add_callout('Expected outcome', 'A working Streamlit application that accepts a task, evolves its surrounding instructions, presents the best candidate and fitness history, and optionally sends that prompt to a local LLM.')

# 2
doc.add_heading('2. BACKGROUND AND THEORETICAL FOUNDATION', level=1)
doc.add_heading('2.1 Generative AI and prompt engineering', level=2)
doc.add_paragraph('A Large Language Model receives a sequence of tokens and predicts subsequent tokens to generate a response. The prompt provides the task and context that condition this generation. A useful prompt commonly defines the model role, relevant context, precise task, constraints, expected output format, and quality checks. These components form the representation used in this project.')
doc.add_heading('2.2 Soft Computing', level=2)
doc.add_paragraph('Soft Computing is a collection of computational approaches that tolerate uncertainty, approximation, and incomplete information to solve complex problems. Common techniques include fuzzy logic, neural networks, evolutionary computation, and probabilistic reasoning. This project uses evolutionary computation, specifically a Genetic Algorithm, to search among alternative prompt structures.')
doc.add_heading('2.3 Genetic Algorithm', level=2)
doc.add_paragraph('A Genetic Algorithm is an optimization method inspired by natural selection. A set of candidate solutions (population) is encoded as chromosomes. Each chromosome is evaluated by a fitness function. Better candidates are more likely to become parents. Crossover combines parts of two parents, while mutation changes selected genes to maintain diversity. Elitism carries top candidates into the next generation.')

# GA terminology table
rows = [
    ('Chromosome', 'One complete candidate prompt represented by six instruction genes.'),
    ('Gene', 'One prompt component: role, context guidance, task, constraints, format, or quality checks.'),
    ('Population', 'A set of candidate prompts evaluated during one generation.'),
    ('Fitness', 'A 0-100 heuristic score for structure, actionability, specificity, reliability guidance, length balance, and clarity.'),
    ('Selection', 'Tournament selection chooses a parent from a randomly sampled group.'),
    ('Crossover', 'Gene-wise recombination selects each instruction component from one of two parents.'),
    ('Mutation', 'A selected gene is replaced with an alternative instruction from its gene pool.'),
    ('Elitism', 'The highest-scoring candidate(s) are copied unchanged into the next generation.'),
]
t=doc.add_table(rows=1, cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
for i,h in enumerate(['GA term','Use in this project']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF',9); shade(t.rows[0].cells[i],'2364AA')
for a,b in rows:
    cells=t.add_row().cells; set_cell_text(cells[0],a,True); set_cell_text(cells[1],b)

doc.add_heading('2.4 Prompt encoding', level=2)
doc.add_paragraph('The chromosome is represented as: X = (g1, g2, g3, g4, g5, g6), where g1 is role, g2 is context guidance, g3 is the fixed user task, g4 is constraints, g5 is output format, and g6 is quality checks. The task gene is kept unchanged during evolution so that every candidate addresses the same user request; the other five instruction genes are evolved.')

# 3
doc.add_heading('3. PROPOSED SYSTEM AND METHODOLOGY', level=1)
doc.add_heading('3.1 System architecture', level=2)
doc.add_paragraph('The application has four main layers: (1) Streamlit user interface, (2) Genetic Algorithm engine, (3) heuristic fitness evaluator, and (4) optional Ollama integration. The user enters a task and configuration values. The GA engine evolves candidate prompt instructions and sends rendered prompts to the fitness evaluator. The best candidate and optimization history are returned to the interface. When configured, the Ollama client forwards the best prompt to a local LLM.')
# architecture table instead of image
arch = [
    ('User Interface (Streamlit)', 'Task, audience, context, GA parameters, charts, downloads'),
    ('Genetic Algorithm Engine', 'Population, tournament selection, crossover, mutation, elitism'),
    ('Fitness Evaluator', 'Heuristic scoring and criterion-wise score breakdown'),
    ('Optional GenAI Adapter', 'Ollama API call; Gemma 3:4B for response generation and Gemma 3:12B for optional judging'),
]
t=doc.add_table(rows=1, cols=2); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['Module','Responsibility']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF'); shade(t.rows[0].cells[i],'2364AA')
for a,b in arch:
    cells=t.add_row().cells; set_cell_text(cells[0],a,True); set_cell_text(cells[1],b)

doc.add_heading('3.2 Fitness function', level=2)
doc.add_paragraph('The built-in evaluator returns a score between 0 and 100. It checks whether the prompt has the expected sections and whether the wording includes actionable instructions, specificity cues, reliability guidance, balanced length, and clear language. The score is designed to be explainable for a classroom demonstration. It is not a semantic evaluation of the generated answer.')
for x in [
    'Structure (12 points): presence of the six expected prompt sections.',
    'Role alignment (8 points): a clearly defined role such as expert, tutor, analyst, or assistant.',
    'Context grounding (15 points): cues for goal, audience, context, assumptions, evidence, uncertainty, examples, or steps.',
    'Reliability constraints (20 points): instructions against unsupported claims, fabrication, guessing, and unacknowledged ambiguity.',
    'Output format (15 points): a usable structure such as title, sections, numbered steps, examples, assumptions, or conclusion.',
    'Quality checks (15 points): checks for verification, completeness, consistency, requirements, gaps, and clarity.',
    'Task specificity (5 points) and length balance (10 points): a sufficiently detailed task and a practical prompt length.'
]: add_bullet(x)
doc.add_heading('3.3 Genetic Algorithm workflow', level=2)
for x in [
    'Read the task and GA configuration from the interface.',
    'Generate the initial population by randomly combining valid instruction genes.',
    'Render each chromosome as a structured prompt and calculate its fitness.',
    'Record the best fitness, average fitness, and population diversity for the generation.',
    'Copy the elite candidate(s) to the next generation.',
    'Use tournament selection to choose two parents; apply gene-wise crossover.',
    'Apply mutation independently to eligible genes according to the mutation rate.',
    'Repeat until the generation limit is reached; return the best candidate.'
]: add_number(x)
doc.add_heading('3.4 Pseudocode', level=2)
p=doc.add_paragraph()
r=p.add_run('INPUT: task, population_size, generations, mutation_rate\nINITIALIZE population with candidate prompt chromosomes\nFOR each generation:\n    EVALUATE fitness of every chromosome\n    RECORD best and average fitness\n    COPY elite chromosome(s) to next_population\n    WHILE next_population is not full:\n        parent_1 = TOURNAMENT_SELECT(population)\n        parent_2 = TOURNAMENT_SELECT(population)\n        child = CROSSOVER(parent_1, parent_2)\n        child = MUTATE(child, mutation_rate)\n        ADD child to next_population\n    population = next_population\nRETURN highest_fitness_chromosome')
r.font.name='Consolas'; r.font.size=Pt(8.5); r.font.color.rgb=RGBColor(35,55,75)
add_callout('Why this is Soft Computing', 'The Genetic Algorithm is an evolutionary optimization technique. It searches a space of candidate prompt configurations using approximate fitness and stochastic operators instead of relying on a fixed exact solution.')

# 4
doc.add_heading('4. SYSTEM IMPLEMENTATION', level=1)
doc.add_heading('4.1 Technology stack', level=2)
tech = [
    ('Python', 'Core programming language and GA implementation'),
    ('Streamlit', 'Interactive web interface and visualization'),
    ('Pandas', 'Tabular experiment data for charts and downloads'),
    ('Requests', 'HTTP communication with the optional Ollama API'),
    ('Ollama (optional)', 'Local LLM runtime; Gemma 3:4B generation and Gemma 3:12B model-based judging'),
    ('Pytest', 'Automated unit testing')
]
t=doc.add_table(rows=1,cols=2); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['Technology','Purpose']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF'); shade(t.rows[0].cells[i],'2364AA')
for a,b in tech:
    cells=t.add_row().cells; set_cell_text(cells[0],a,True); set_cell_text(cells[1],b)
doc.add_heading('4.2 Main modules', level=2)
for h,body in [
    ('app.py', 'Defines the Streamlit interface, accepts user input, invokes the optimizer, displays metric cards and charts, and provides TXT/JSON downloads.'),
    ('src/ga_optimizer.py', 'Defines the PromptGenome representation, gene pools, heuristic scoring, initialization, tournament selection, crossover, mutation, elitism, and the optimization loop.'),
    ('src/ollama_client.py', 'Checks the Ollama endpoint and provides optional functions to generate a model response or request an LLM-based prompt score.'),
    ('tests/test_ga_optimizer.py', 'Checks score bounds, output structure, reproducibility for a fixed random seed, and invalid input handling.')
]:
    doc.add_heading(h, level=3); doc.add_paragraph(body)
doc.add_heading('4.3 Execution procedure', level=2)
for x in [
    'Install Python 3.10 or newer.',
    'Create and activate a virtual environment.',
    'Install dependencies using pip install -r requirements.txt.',
    'Start the application using python -m streamlit run app.py.',
    'Enter a task, select the intended audience, and set population size, generations, and mutation rate.',
    'Select Optimize prompt, inspect the best candidate and fitness chart, and download the result.',
    'Connect to the installed Ollama runtime. The app detects Gemma 3:4B and Gemma 3:12B if present and uses them for generation and optional judging.'
]: add_number(x)
add_callout('Local GenAI integration', 'The app detects locally installed Ollama models. Gemma 3:4B is recommended for response generation and Gemma 3:12B for optional LLM-as-a-judge scoring. The Genetic Algorithm can also run without a model or API key.')

# 5
doc.add_heading('5. TESTING AND EXPERIMENTAL RESULTS', level=1)
doc.add_heading('5.1 Unit testing', level=2)
tests = [
    ('Fitness score bounds', 'A representative prompt is scored; score must remain between 0 and 100.', 'Passed'),
    ('Optimization output', 'Optimizer returns a best prompt and one history record per generation.', 'Passed'),
    ('Reproducibility', 'Same input and random seed produce the same best prompt and score.', 'Passed'),
    ('Input validation', 'An empty task raises a ValueError.', 'Passed'),
]
t=doc.add_table(rows=1,cols=3); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['Test','Description','Observed status']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF',8.5); shade(t.rows[0].cells[i],'2364AA')
for row in tests:
    cells=t.add_row().cells
    for i,v in enumerate(row): set_cell_text(cells[i],v, i==2, '137547' if i==2 else None, 8.2)
doc.add_paragraph('The delivered automated test suite contains four unit tests. The tests were executed in the build environment and all four passed. Re-run the test command on the submission machine to verify the local environment.')
doc.add_heading('5.2 Demonstration configuration', level=2)
params = [('Population size','18'),('Generations','12'),('Mutation rate','0.25'),('Random seed','42'),('Fitness scale','0-100 heuristic score')]
t=doc.add_table(rows=1,cols=2); t.style='Table Grid'
for i,h in enumerate(['Parameter','Value']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF'); shade(t.rows[0].cells[i],'2364AA')
for a,b in params:
    cells=t.add_row().cells; set_cell_text(cells[0],a,True); set_cell_text(cells[1],b)
doc.add_heading('5.3 Sample experiment observations', level=2)
results = [
    ('Explain cloud computing to a beginner with a practical example.', '13.00', '80.25'),
    ('Summarize advantages and disadvantages of renewable energy for a college assignment.', '10.00', '80.25'),
    ('Create a three-day study plan for a student preparing for a Python programming test.', '10.00', '80.25'),
]
t=doc.add_table(rows=1,cols=3); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['Sample task','Simple baseline score','Best evolved score']): set_cell_text(t.rows[0].cells[i],h,True,'FFFFFF',8.2); shade(t.rows[0].cells[i],'2364AA')
for row in results:
    cells=t.add_row().cells
    for i,v in enumerate(row): set_cell_text(cells[i],v,False,None,8.0)
doc.add_paragraph('These values are example runs from the included heuristic evaluator with the fixed demonstration configuration. The baseline is a minimal instruction of the form “Complete this task: [task]”. A higher evolved score means the prompt satisfies more of the evaluator\'s structural criteria. It must not be interpreted as a 100% accuracy rate, a measured improvement in factuality, or proof that a language model produces a better answer.')
doc.add_heading('5.4 Discussion', level=2)
doc.add_paragraph('The prototype demonstrates how evolutionary operators can search over prompt components and preserve high-scoring combinations. The criterion breakdown makes the fitness score inspectable. The main limitation of the current experiment is that the fitness function evaluates prompt form rather than downstream answer quality. A rigorous evaluation should run a fixed benchmark through both baseline and evolved prompts, use the same LLM settings, and compare task success, factuality, completeness, latency, and token usage. This is an important direction for further development.')

# 6
doc.add_heading('6. LIMITATIONS, FUTURE SCOPE AND CONCLUSION', level=1)
doc.add_heading('6.1 Limitations', level=2)
for x in [
    'The built-in fitness function is heuristic and primarily measures the structure and clarity of a prompt.',
    'The instruction gene pools are predefined; they may not contain the best instruction for every domain or task.',
    'A high structural fitness score does not guarantee a correct, safe, or factually grounded LLM response.',
    'Ollama-based generation requires a compatible local model and sufficient machine resources.',
    'LLM-as-a-judge scores are model-generated opinions and may be inconsistent or biased.'
]: add_bullet(x)
doc.add_heading('6.2 Future enhancements', level=2)
for x in [
    'Introduce benchmark datasets with task-specific metrics to measure actual response quality.',
    'Evaluate baseline and evolved prompts across multiple models using identical settings.',
    'Add semantic similarity, factual consistency, human feedback, latency, and token cost to the fitness function.',
    'Automatically learn new gene variants from successful prompts and user feedback.',
    'Use multi-objective optimization to balance answer quality, response length, latency, and cost.'
]: add_bullet(x)
doc.add_heading('6.3 Conclusion', level=2)
doc.add_paragraph('The Genetic Algorithm-Based Prompt Optimizer demonstrates the application of Soft Computing to a Generative AI workflow. A prompt is encoded as a chromosome of instruction components, and an evolutionary search process uses selection, crossover, mutation, and elitism to identify a high-scoring structured prompt. The Streamlit interface makes the optimization process observable and provides downloadable results. Optional Ollama integration connects the evolved prompt to a local LLM. The prototype meets its goal of demonstrating genetic prompt-structure optimization while clearly separating heuristic prompt scoring from actual LLM answer-quality evaluation.')
doc.add_heading('REFERENCES', level=1)
refs = [
    'Holland, J. H. (1975). Adaptation in Natural and Artificial Systems. University of Michigan Press.',
    'Goldberg, D. E. (1989). Genetic Algorithms in Search, Optimization, and Machine Learning. Addison-Wesley.',
    'Brown, T. B., et al. (2020). Language Models are Few-Shot Learners. Advances in Neural Information Processing Systems, 33.',
    'Streamlit Documentation. https://docs.streamlit.io/',
    'Ollama Documentation. https://docs.ollama.com/',
    'Google. Gemma model documentation. https://ai.google.dev/gemma',
    'Python Documentation. https://docs.python.org/3/'
]
for x in refs: add_bullet(x)
add_callout('Submission reminder', 'Replace the cover-page placeholders with your correct student and institution details. Capture screenshots from your own execution and verify the application on the machine used for demonstration.')

report_path = DOCS / 'Project_Report.docx'
doc.save(report_path)

# ---------- PPTX PRESENTATION ----------
prs = Presentation()
prs.slide_width = PInches(13.333)
prs.slide_height = PInches(7.5)
BL = PRGB(16,42,67); BLUE = PRGB(35,100,170); LIGHT = PRGB(238,245,251); WHITE = PRGB(255,255,255); DARK = PRGB(45,55,70); MUTED = PRGB(115,130,145); GREEN = PRGB(19,117,71)

def set_bg(slide, color=WHITE):
    fill = slide.background.fill; fill.solid(); fill.fore_color.rgb = color

def textbox(slide, x,y,w,h,text,size=18,color=DARK,bold=False,font='Aptos',align=PP_ALIGN.LEFT):
    shape=slide.shapes.add_textbox(PInches(x),PInches(y),PInches(w),PInches(h))
    tf=shape.text_frame; tf.clear(); tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=text; r.font.name=font; r.font.size=PPt(size); r.font.bold=bold; r.font.color.rgb=color
    return shape

def title(slide, head, sub=None):
    textbox(slide,.55,.28,12.2,.55,head,26,BL,True)
    if sub: textbox(slide,.58,.88,12.0,.38,sub,11,MUTED)
    # small accent rule
    sh=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,PInches(.58),PInches(1.32),PInches(.85),PInches(.06)); sh.fill.solid(); sh.fill.fore_color.rgb=BLUE; sh.line.fill.background()

def bullet_box(slide, x,y,w,h, items, size=18):
    shape=slide.shapes.add_textbox(PInches(x),PInches(y),PInches(w),PInches(h))
    tf=shape.text_frame; tf.clear(); tf.word_wrap=True
    for i,item in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.text=item; p.level=0; p.font.name='Aptos'; p.font.size=PPt(size); p.font.color.rgb=DARK; p.space_after=PPt(12)
        p._p.get_or_add_pPr().insert(0, __import__('pptx').oxml.parse_xml('<a:buChar xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" char="•"/>'))
    return shape

def card(slide,x,y,w,h,head,body,accent=BLUE):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,PInches(x),PInches(y),PInches(w),PInches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb=LIGHT; sh.line.color.rgb=PRGB(215,226,237)
    textbox(slide,x+.18,y+.15,w-.36,.38,head,15,accent,True)
    textbox(slide,x+.18,y+.62,w-.36,h-.75,body,11,DARK)

# Slide 1
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s,BL)
textbox(s,.9,1.0,11.7,.45,'MINI PROJECT  |  GENERATIVE AI + SOFT COMPUTING',14,PRGB(140,190,235),True)
textbox(s,.9,1.8,11.5,1.45,'GENETIC ALGORITHM-BASED\nPROMPT OPTIMIZER',34,WHITE,True)
textbox(s,.95,3.55,10.8,.65,'A Soft Computing Approach to Improving Instructions for Generative AI',18,PRGB(205,220,235))
textbox(s,.95,5.25,11,.65,'Presented by: [Student Name]   |   USN: [Your USN]\nDepartment of Computer Science and Engineering',13,WHITE)
textbox(s,.95,6.78,11,.3,'Project presentation  •  Academic Year 2026–2027',10,PRGB(140,165,190))

# Slide 2
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Problem statement','Why prompt quality matters in Generative AI')
card(s,.7,1.7,3.8,2.1,'The challenge','Vague prompts may omit context, constraints, intended audience, and output format.')
card(s,4.8,1.7,3.8,2.1,'Manual refinement','Users repeatedly rewrite prompts and compare responses to find a useful instruction.')
card(s,8.9,1.7,3.8,2.1,'Proposed approach','Use a Genetic Algorithm to evolve structured prompt components and rank candidates.')
textbox(s,.9,4.55,11.5,1.1,'Objective: Automatically search for a well-structured prompt while keeping the original task unchanged.',22,BL,True,align=PP_ALIGN.CENTER)

# Slide 3
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Concepts used','Generative AI meets Soft Computing')
card(s,.8,1.75,5.6,3.9,'Generative AI','• Large Language Model (LLM)\n• Prompt engineering\n• Local execution using Ollama\n• Gemma 3:4B for prompt execution\n• Gemma 3:12B for optional LLM judging.',BLUE)
card(s,6.9,1.75,5.6,3.9,'Soft Computing','• Genetic Algorithm (evolutionary optimization)\n• Population and chromosome encoding\n• Fitness evaluation\n• Selection, crossover, mutation, and elitism.',GREEN)

# Slide 4 architecture
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'System architecture','Four modules connected through a simple workflow')
boxes=[(.65,2.1,2.55,1.25,'User Interface','Streamlit inputs'),(3.75,2.1,2.55,1.25,'GA Engine','Evolutionary search'),(6.85,2.1,2.55,1.25,'Fitness Evaluator','Heuristic score'),(9.95,2.1,2.55,1.25,'Optional LLM','Ollama API')]
for x,y,w,h,a,b in boxes:
    card(s,x,y,w,h,a,b)
for x1,x2 in [(3.2,3.75),(6.3,6.85),(9.4,9.95)]:
    conn=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,PInches(x1),PInches(2.72),PInches(x2),PInches(2.72)); conn.line.color.rgb=BLUE; conn.line.width=PPt(2)
textbox(s,1.0,4.35,11.3,1.15,'The user enters a task → the GA evolves instruction genes → the evaluator scores candidates → the best prompt is displayed and can optionally be executed by an LLM.',17,DARK,align=PP_ALIGN.CENTER)

# Slide 5 encoding
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Chromosome encoding','A candidate prompt is represented by six genes')
genes=[('G1','Role'),('G2','Context guidance'),('G3','User task (fixed)'),('G4','Constraints'),('G5','Output format'),('G6','Quality checks')]
for i,(g,lbl) in enumerate(genes):
    x=.55+i*2.12
    sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,PInches(x),PInches(2.3),PInches(1.85),PInches(1.5)); sh.fill.solid(); sh.fill.fore_color.rgb=LIGHT; sh.line.color.rgb=BLUE
    textbox(s,x+.1,2.52,1.65,.35,g,14,BLUE,True,align=PP_ALIGN.CENTER)
    textbox(s,x+.08,3.03,1.7,.45,lbl,12,BL,True,align=PP_ALIGN.CENTER)
textbox(s,.95,4.55,11.4,.8,'The task gene stays unchanged so every candidate solves the same request. The remaining instruction genes evolve.',17,DARK,align=PP_ALIGN.CENTER)

# Slide 6 GA loop
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Genetic Algorithm workflow','Evolutionary operations used in the prototype')
steps=[('1. Initialize','Create candidate prompts'),('2. Evaluate','Calculate fitness score'),('3. Select','Tournament selection'),('4. Crossover','Combine parent genes'),('5. Mutate','Replace selected genes'),('6. Preserve','Elitism and next generation')]
for i,(h,b) in enumerate(steps):
    col=i%3; row=i//3
    card(s,.75+col*4.15,1.75+row*2.2,3.65,1.55,h,b)
textbox(s,1.0,6.45,11.3,.38,'Repeat until the generation limit is reached; return the highest-fitness prompt.',14,BLUE,True,align=PP_ALIGN.CENTER)

# Slide 7 fitness
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Fitness evaluation','Explainable heuristic scoring (0–100)')
fit=[('Structure','Required prompt sections'),('Role & task','Clear role and fixed task'),('Context grounding','Audience, assumptions, evidence'),('Reliability','Avoid invented or unsupported claims'),('Output format','Sections, steps, examples, tables'),('Quality & length','Verification, consistency, proportionate detail')]
for i,(h,b) in enumerate(fit):
    x=.85+(i%2)*6.05; y=1.65+(i//2)*1.55
    card(s,x,y,5.45,1.15,h,b)
textbox(s,.9,6.45,11.6,.35,'Important: the heuristic score measures prompt structure, not answer accuracy.',13,PRGB(180,75,45),True,align=PP_ALIGN.CENTER)

# Slide 8 results
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s); title(s,'Testing and sample observations','Automated tests and demonstration runs')
card(s,.8,1.65,3.6,1.7,'Unit tests','4 automated tests passed in the build environment.')
card(s,4.85,1.65,3.6,1.7,'Demo configuration','Population 18  •  Generations 12\nMutation rate 0.25  •  Seed 42')
card(s,8.9,1.65,3.6,1.7,'Sample score','Baseline: 10.00–13.00\nBest evolved: 80.25 (heuristic)')
textbox(s,1.0,4.25,11.3,1.15,'The higher score indicates that the evolved prompt satisfies more structural criteria. It is not a 100% accuracy rate or proof of better model output.',16,DARK,align=PP_ALIGN.CENTER)

# Slide 9 conclusion
s=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s,BL)
textbox(s,.9,.6,11.5,.65,'CONCLUSION & FUTURE SCOPE',26,WHITE,True)
textbox(s,1.0,1.65,11.0,1.15,'The prototype demonstrates how a Genetic Algorithm can evolve the structure of prompts used in a Generative AI workflow.',21,WHITE,True)
textbox(s,1.05,3.2,10.8,2.0,'Future scope\n• Evaluate generated answers on benchmark tasks\n• Compare multiple LLMs using the same prompts\n• Include factuality, latency, and token cost in fitness\n• Learn new prompt genes from user feedback',16,PRGB(205,220,235))
textbox(s,1.05,6.55,10.8,.38,'Thank you  |  Questions?',15,PRGB(140,190,235),True)

ppt_path = DOCS / 'Project_Presentation.pptx'
prs.save(ppt_path)
print(report_path)
print(ppt_path)
