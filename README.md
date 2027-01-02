
# NASA Open Data–Based AI Evaluation System

## Project Overview

This project demonstrates an AI evaluation framework built using publicly available NASA data and a locally hosted Large Language Model (LLM).

The system evaluates AI-generated answers for factual accuracy, data completeness, and hallucination refusal using Python, Pytest, Ollama, and Promptfoo.

### System Architecture
![NASA AI Evaluation System Architecture](images/architecture.png)
### Data Source

NASA reference data is collected from the NASA Science website's public APOD data endpoint.

Source: https://science.nasa.gov/wp-json/wp/v2/apod-basic/

## Project Objectives

- Retrieve and process NASA open data.
- Build a reference dataset for AI evaluation.
- Generate answers using a locally hosted LLM.
- Evaluate AI responses against expected answers.
- Test whether the model refuses to answer questions unsupported by the reference data.
- Automate evaluation using Pytest and Promptfoo.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Evaluation logic and data processing |
| NASA Open Data | Reference data |
| Ollama | Local LLM execution |
| Llama 3.2 (3B) | AI answer generation |
| Pytest | Automated testing |
| Promptfoo | LLM evaluation |
| JSON | Reference and evaluation datasets |
| Git and GitHub | Version control |

## Project Structure

```text
nasa-ai-evaluation-system/
│
├── data/
│   ├── evaluation_dataset.json
│   └── nasa_reference_data.json
│
├── images/
│   ├── architecture.png
│   ├── evaluation-comparison.png
│   ├── evaluation-details.png
│   ├── evaluation-results.png
│   ├── promptfoo-details.png
│   ├── promptfoo-results.png
│   └── pytest-results.png
│
├── tests/
│   └── test_evaluator.py
│
├── ai_evaluator.py
├── evaluator.py
├── nasa_api.py
├── nasa_qa.py
├── promptfooconfig.yaml
├── .gitignore
└── README.md
```

## Evaluation Categories

The evaluation dataset currently contains four test cases:

1. Factual Accuracy – Verify the NASA record title.
2. Factual Accuracy – Verify the NASA record date.
3. Data Completeness – Check whether an explanation is present.
4. Hallucination Detection – Check whether the model refuses to answer when information is unavailable in the reference data.

## Evaluation Results

### Python-based Evaluation

| Metric | Result |
|---|---:|
| Total Tests | 4 |
| Passed | 4 |
| Failed | 0 |
| Accuracy | 100% |

### Promptfoo Evaluation

| Metric | Result |
|---|---:|
| Total Tests | 4 |
| Passed | 4 |
| Failed | 0 |
| Pass Rate | 100% |

**Evaluation Limitation:** These results are based on four test cases and basic text-matching/refusal-phrase checks. They represent an initial baseline, not a comprehensive measurement of factual accuracy or hallucination prevention.
### Actual Python Evaluation Output

![Evaluation Details](images/evaluation-details.png)

![Evaluation Summary](images/evaluation-results.png)

### Promptfoo Evaluation Results

Promptfoo was used to evaluate the NASA question-answering system with four test cases, including factual accuracy and refusal when information was not available in the reference data.

![Promptfoo Evaluation Details](images/promptfoo-details.png)

![Promptfoo Evaluation Summary](images/promptfoo-results.png)

**Results:**
- Total test cases: 4
- Passed: 4
- Failed: 0
- Errors: 0
- Pass rate: 100%
### Pytest Automated Test Results

![Pytest Results](images/pytest-results.png)


### Evaluation Results Across Testing Frameworks

![NASA AI Evaluation Results](images/evaluation-comparison.png)


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anjali-125/nasa-ai-evaluation-system.git
cd nasa-ai-evaluation-system
```

### 2. Install Python dependencies

```bash
py -m pip install requests python-dotenv ollama pytest
```

### 3. Install and start Ollama

Download Ollama:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:3b
```

### 4. Run the Python evaluation

```bash
py ai_evaluator.py
```

### 5. Run Pytest

```bash
py -m pytest -v
```

### 6. Install Promptfoo

Install Node.js and npm, then run:

```bash
npm.cmd install -g promptfoo
```

Run the evaluation:

```bash
promptfoo.cmd eval
```

## Key Learning Outcomes

- LLM evaluation and testing
- AI response validation
- Factual accuracy testing
- Hallucination-refusal testing
- Python-based test automation
- Prompt engineering
- Pytest and Promptfoo
- Working with public API data
- Git and GitHub workflows

## Future Improvements

- Expand the evaluation dataset.
- Add more complex hallucination scenarios.
- Implement semantic similarity evaluation.
- Add evidence-based groundedness checks.
- Integrate continuous integration using GitHub Actions.
- Generate detailed evaluation reports.

## Author

## Author

**AI Evaluation / QA Portfolio Project**

Developed as a hands-on project to explore LLM evaluation, test automation, factual accuracy, and AI quality assurance.

**Contact:** anjaliraon56@gamil.com

**GitHub:** [Anjali-125](https://github.com/Anjali-125)
