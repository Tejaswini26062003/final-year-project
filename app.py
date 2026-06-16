from flask import Flask, render_template, request
from backend import funforfrontend
from rouge_score import rouge_scorer
import logging

# Initialize Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)

@app.route('/')
def home():
    return render_template('home.html')  # Serve the home page

@app.route('/index')
def index():
    return render_template('index.html')  # Serve the index page

@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    if request.method == 'POST':
        rawtext = request.form['rawtext'].strip()

        if not rawtext:
            return render_template('summary.html', error="Please provide valid input text.")

        # Generate summary and calculate scores
        try:
            # Get the generated summary and the original text
            summary, original_text = funforfrontend(rawtext)

            # Calculate ROUGE scores
            scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)
            scores = scorer.score(original_text, summary)

            # Prepare ROUGE scores for display
            formatted_scores = {
                "ROUGE-1": {
                    "Precision": round(scores['rouge1'].precision, 4),
                    "Recall": round(scores['rouge1'].recall, 4),
                    "F1-Score": round(scores['rouge1'].fmeasure, 4)
                },
                "ROUGE-2": {
                    "Precision": round(scores['rouge2'].precision, 4),
                    "Recall": round(scores['rouge2'].recall, 4),
                    "F1-Score": round(scores['rouge2'].fmeasure, 4)
                },
                "ROUGE-L": {
                    "Precision": round(scores['rougeL'].precision, 4),
                    "Recall": round(scores['rougeL'].recall, 4),
                    "F1-Score": round(scores['rougeL'].fmeasure, 4)
                }
            }

            logging.info("ROUGE Scores: %s", formatted_scores)

        except Exception as e:
            logging.error("Error in processing: %s", e)
            return render_template('summary.html', error="An error occurred while processing your request.")

        # Pass data to the summary template
        return render_template(
            'summary.html',
            summary=summary,
            original_text=original_text,
            scores=formatted_scores
        )

    # For GET requests, redirect to home
    return render_template('home.html')

if __name__ == "__main__":
    app.run(debug=True)
