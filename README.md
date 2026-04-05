# WhatsApp Chat Analyzer (ML Project)

This project is a machine learning-based WhatsApp chat analyzer that extracts meaningful insights from exported chat data. It helps in understanding communication patterns, user activity, and overall sentiment in conversations.

---

## Features

* Chat statistics (total messages, words, media, links)
* Most active users analysis
* Timeline analysis (daily and monthly activity)
* Word frequency analysis
* Emoji usage analysis
* Sentiment analysis using machine learning
* Data visualization

---

## Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib / Seaborn
* WordCloud
* NLTK / TextBlob / Scikit-learn
* Streamlit or Flask (for interface)

---

## Project Structure

```
├── app.py
├── preprocessor.py
├── helper.py
├── model/
├── data/
├── requirements.txt
└── README.md
```

---

## Installation

1. Clone the repository

```
git clone https://github.com/your-username/whatsapp-chat-analyzer.git
cd whatsapp-chat-analyzer
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the application

```
streamlit run app.py
```

or

```
python app.py
```

---

## How to Use

1. Export a WhatsApp chat:

   * Open chat → click menu → export chat (without media)

2. Upload the exported `.txt` file into the application

3. View analysis including:

   * Message trends
   * Active participants
   * Common words
   * Sentiment insights

---

## Machine Learning Component

* Text preprocessing (cleaning, tokenization, stopword removal)
* Feature extraction using TF-IDF or CountVectorizer
* Sentiment classification using machine learning models

---

## Future Improvements

* Deep learning-based sentiment analysis
* Topic modeling and clustering
* Improved user interface
* Real-time chat analytics

---

## License

This project is open-source and available under the MIT License.

---

## Author

Created as a learning project to explore data analysis and machine learning concepts.
