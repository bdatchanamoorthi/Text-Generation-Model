# GPT-2 Text Generation Model

A Natural Language Generation (NLG) project that uses the **GPT-2** transformer model to generate coherent and context-aware paragraphs from user-provided prompts. Built with the **Hugging Face Transformers** library and **PyTorch**, this project demonstrates how pre-trained language models can be used for AI-powered text generation.

##  Project Overview

The application accepts a topic or prompt from the user and generates meaningful text using the pre-trained GPT-2 model. Users can customize text generation by adjusting parameters such as maximum length, temperature, top-k, and top-p sampling.

##  Features

* Generate coherent paragraphs from any user prompt.
* Uses the pre-trained GPT-2 language model.
* Supports customizable generation parameters.
* Interactive Jupyter Notebook implementation.
* Save generated text to a `.txt` file.
* Beginner-friendly and easy to extend.

##  Technologies Used

* Python 3.x
* PyTorch
* Hugging Face Transformers
* Jupyter Notebook

##  Project Structure

```text
├── Text_Generation_GPT2.ipynb
├── generated_text.txt
├── requirements.txt
└── README.md
```

##  Installation

1. Clone the repository:

```bash
git clone https://github.com/bdatchanamoorthi/gpt2-text-generation.git
```

2. Navigate to the project folder:

```bash
cd gpt2-text-generation
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install transformers torch accelerate sentencepiece
```

##  Usage

1. Open the Jupyter Notebook.
2. Run all cells.
3. Enter a prompt when prompted.
4. The model will generate a coherent paragraph based on the input.
5. Optionally save the generated output to a text file.

### Example

**Input**

```text
Artificial Intelligence
```

**Output**

```text
Artificial Intelligence is transforming industries by enabling machines to learn from data and make intelligent decisions. From healthcare and education to finance and manufacturing, AI is improving efficiency, automation, and innovation across various domains.
```

##  Applications

* AI Content Generation
* Creative Writing Assistance
* Story Generation
* Educational Projects
* Natural Language Processing (NLP)
* Chatbot Prototyping

##  Learning Outcomes

* Understanding transformer-based language models.
* Using GPT-2 for Natural Language Generation (NLG).
* Working with Hugging Face Transformers.
* Controlling text generation using sampling parameters.
* Building interactive AI applications with Python.

##  Future Enhancements

* Fine-tune GPT-2 on custom datasets.
* Develop a web application using Streamlit or Flask.
* Add support for multiple language models.
* Integrate grammar correction and text summarization.
* Deploy the model on cloud platforms.

## License

This project is intended for educational and learning purposes.
