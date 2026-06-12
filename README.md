# PDF Classifier

A Python-based machine learning project that automatically classifies PDF documents into categories such as  Invoice, Resume, and Research Paper.

## Features

 Extracts text from PDF files
 Classifies documents into predefined categories
 Generates confidence scores for predictions
 Saves results in CSV format
 Supports batch processing of multiple PDFs

## Project Structure

```text
pdf_classifier/
│
├── pdfs/                  # Input PDF documents
├── output/
│   └── results.csv        # Classification results
├── pdf_making.py          # PDF generation utility
├── text.ipynb             # Model development notebook
├── requirements.txt       # Required packages
├── results.csv            # Prediction results
├── main.py                # Main execution script
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository

```bash
git clone <your-repository-url>
cd pdf_classifier
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Place PDF files inside the `pdfs/` folder and run:

```bash
python main.py
```

The classification results will be generated in:

```text
output/results.csv
```

## Example Output

| File Name     | Category       | Confidence |
| ------------- | -------------- | ---------- |
| invoice_1.pdf | Invoice        | 0.96       |
| resume_1.pdf  | Resume         | 0.96       |
| paper_1.pdf   | Research Paper | 0.95       |

## Technologies Used

 Python
 Pandas
 Scikit-learn
 Jupyter Notebook
 PDF Processing Libraries

## Future Improvements

 Support for more document categories
 Deep learning-based classification
 Web interface for file uploads
 Real-time document prediction

## Author

Shweta Kumawat
B.Tech Final Year Student
Data Science Intern
