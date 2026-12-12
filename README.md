# Banglish Fake News Detection with Web Evidence Retrieval

An end-to-end fake news detection system designed for **Bangla** and **basic Banglish** (code-mixed Bengali-English) text, combining a fast classical machine learning classifier with live web evidence retrieval for claim verification.

## Overview

Social media misinformation in Bangladesh frequently blends standard Bangla script with romanized Bengali and English words ("Banglish"). This project addresses both scripts using a **Hybrid Word + Character TF-IDF Linear SVM** pipeline paired with an automated web evidence retrieval module that surfaces corroborating or contradicting sources alongside the model's prediction.

### Key Highlights
* **Bilingual / Code-Mixed Support:** Handles native Bangla script as well as basic Banglish inputs.
* **Hybrid Feature Extraction:** Combines word-level n-grams (capturing semantic context) with character-level n-grams (handling spelling variations, transliterations, and out-of-vocabulary Banglish tokens).
* **Web Evidence Retrieval:** Queries external web sources to fetch supporting context and reference links for user-submitted claims.
* **Lightweight & Fast Inference:** Linear SVM architecture enables low-latency predictions suitable for interactive web deployment without heavy GPU overhead.

---

## Dataset & Model Performance

The classification pipeline was trained and evaluated on **57,908 usable news records** spanning authentic and fabricated articles across Bangla and basic Banglish formats.

| Metric | Score |
| :--- | :--- |
| **Usable Dataset Size** | 57,908 records |
| **Feature Representation** | Hybrid Word + Character TF-IDF |
| **Classifier** | Linear Support Vector Machine (Linear SVM) |
| **Test Accuracy** | **94.08%** |
| **Test Macro F1-Score** | **89.10%** |

---

## System Architecture

1. **Text Preprocessing & Normalization:** Cleans punctuation, URLs, and noisy characters while preserving Bangla Unicode ranges and romanized Banglish tokens.
2. **Hybrid TF-IDF Vectorization:** Extracts parallel word n-gram and character n-gram feature matrices and concatenates them into a unified sparse representation.
3. **Linear SVM Classification:** Computes decision boundary scores and predicted authenticity labels (`Real` vs. `Fake`).
4. **Web Evidence Retrieval:** Extracts key terms from the input claim, searches live web sources, and displays relevant articles to help users verify the classification.

---

## Project Structure

```text
Banglish-Fake-News-Detection/
├── app/                     # Web application UI & API routes
├── data/                    # Dataset directory (ignored in git; see .gitignore)
├── models/                  # Serialized TF-IDF vectorizers & Linear SVM artifacts
├── notebooks/               # EDA, preprocessing, and model evaluation notebooks
├── src/
│   ├── preprocessing.py     # Bangla & Banglish text cleaning pipeline
│   ├── features.py          # Hybrid word + character TF-IDF builder
│   ├── train.py             # Model training and evaluation script
│   └── evidence.py          # Web evidence search and retrieval module
├── .gitignore
├── requirements.txt
└── README.md
