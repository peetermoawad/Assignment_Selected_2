"""Download the StudyMate knowledge base (AI/ML educational documents) from the
official GitHub repositories of scikit-learn, Keras, TensorFlow, Hugging Face and
Google DeepMind, and convert each one to clean plain text.

Run once:  python src/fetch_documents.py
Output:    data/documents/*.txt  and  data/sources.csv
"""
import csv, json, re, sys
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "data" / "raw", ROOT / "data" / "documents"
GH = "https://raw.githubusercontent.com/"

# (file name, title, publisher, repo path, format, public page the text came from)
DOCS = [
 ("sklearn_getting_started", "Getting Started with scikit-learn", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/getting_started.rst", "rst", "https://scikit-learn.org/stable/getting_started.html"),
 ("sklearn_tutorial_basic", "An Introduction to Machine Learning with scikit-learn (Supervised vs Unsupervised Learning)", "Scikit-learn", "scikit-learn/scikit-learn/1.4.2/doc/tutorial/basic/tutorial.rst", "rst", "https://scikit-learn.org/1.4/tutorial/basic/tutorial.html"),
 ("sklearn_tutorial_settings", "Statistical Learning: The Setting and the Estimator Object", "Scikit-learn", "scikit-learn/scikit-learn/1.4.2/doc/tutorial/statistical_inference/settings.rst", "rst", "https://scikit-learn.org/1.4/tutorial/statistical_inference/settings.html"),
 ("sklearn_tutorial_supervised", "Supervised Learning: Predicting an Output Variable from High-Dimensional Observations", "Scikit-learn", "scikit-learn/scikit-learn/1.4.2/doc/tutorial/statistical_inference/supervised_learning.rst", "rst", "https://scikit-learn.org/1.4/tutorial/statistical_inference/supervised_learning.html"),
 ("sklearn_tutorial_unsupervised", "Unsupervised Learning: Seeking Representations of the Data", "Scikit-learn", "scikit-learn/scikit-learn/1.4.2/doc/tutorial/statistical_inference/unsupervised_learning.rst", "rst", "https://scikit-learn.org/1.4/tutorial/statistical_inference/unsupervised_learning.html"),
 ("sklearn_linear_models", "Linear Models (Regression & Classification)", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/linear_model.rst", "rst", "https://scikit-learn.org/stable/modules/linear_model.html"),
 ("sklearn_svm", "Support Vector Machines", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/svm.rst", "rst", "https://scikit-learn.org/stable/modules/svm.html"),
 ("sklearn_decision_trees", "Decision Trees", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/tree.rst", "rst", "https://scikit-learn.org/stable/modules/tree.html"),
 ("sklearn_neural_networks", "Neural Network Models (Supervised)", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/neural_networks_supervised.rst", "rst", "https://scikit-learn.org/stable/modules/neural_networks_supervised.html"),
 ("sklearn_clustering", "Clustering (Unsupervised Learning)", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/clustering.rst", "rst", "https://scikit-learn.org/stable/modules/clustering.html"),
 ("sklearn_decomposition", "Decomposing Signals / PCA (Unsupervised Learning)", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/decomposition.rst", "rst", "https://scikit-learn.org/stable/modules/decomposition.html"),
 ("sklearn_preprocessing", "Preprocessing Data", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/preprocessing.rst", "rst", "https://scikit-learn.org/stable/modules/preprocessing.html"),
 ("sklearn_cross_validation", "Cross-validation, Overfitting and Model Selection", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/cross_validation.rst", "rst", "https://scikit-learn.org/stable/modules/cross_validation.html"),
 ("sklearn_model_evaluation", "Metrics and Scoring: Evaluating Model Quality", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/model_evaluation.rst", "rst", "https://scikit-learn.org/stable/modules/model_evaluation.html"),
 ("sklearn_ensembles", "Ensembles: Gradient Boosting, Random Forests, Bagging", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/ensemble.rst", "rst", "https://scikit-learn.org/stable/modules/ensemble.html"),
 ("sklearn_neighbors", "Nearest Neighbors", "Scikit-learn", "scikit-learn/scikit-learn/main/doc/modules/neighbors.rst", "rst", "https://scikit-learn.org/stable/modules/neighbors.html"),
 ("keras_sequential_model", "The Sequential Model (Keras)", "Keras", "keras-team/keras-io/master/guides/md/sequential_model.md", "md", "https://keras.io/guides/sequential_model/"),
 ("keras_functional_api", "The Functional API (Keras)", "Keras", "keras-team/keras-io/master/guides/md/functional_api.md", "md", "https://keras.io/guides/functional_api/"),
 ("keras_transfer_learning", "Transfer Learning and Fine-tuning (Keras)", "Keras", "keras-team/keras-io/master/guides/md/transfer_learning.md", "md", "https://keras.io/guides/transfer_learning/"),
 ("tf_quickstart_beginner", "TensorFlow 2 Quickstart for Beginners", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/quickstart/beginner.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/quickstart/beginner"),
 ("tf_basic_classification", "Basic Classification: Classify Images of Clothing", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/keras/classification.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/keras/classification"),
 ("tf_regression", "Basic Regression: Predict Fuel Efficiency", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/keras/regression.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/keras/regression"),
 ("tf_overfit_underfit", "Overfit and Underfit", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/keras/overfit_and_underfit.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/keras/overfit_and_underfit"),
 ("tf_image_classification", "Image Classification", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/images/classification.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/images/classification"),
 ("tf_cnn", "Convolutional Neural Network (CNN)", "TensorFlow", "tensorflow/docs/master/site/en/tutorials/images/cnn.ipynb", "ipynb", "https://www.tensorflow.org/tutorials/images/cnn"),
 ("hf_nlp_intro", "Natural Language Processing and Large Language Models", "Hugging Face", "huggingface/course/main/chapters/en/chapter1/2.mdx", "mdx", "https://huggingface.co/learn/llm-course/chapter1/2"),
 ("hf_transformers_what_can_they_do", "Transformers, What Can They Do?", "Hugging Face", "huggingface/course/main/chapters/en/chapter1/3.mdx", "mdx", "https://huggingface.co/learn/llm-course/chapter1/3"),
 ("hf_how_transformers_work", "How Do Transformers Work?", "Hugging Face", "huggingface/course/main/chapters/en/chapter1/4.mdx", "mdx", "https://huggingface.co/learn/llm-course/chapter1/4"),
 ("deepmind_fun_with_language", "Fun with Language (Language Models)", "Google DeepMind", "google-deepmind/educational/master/colabs/introductory/fun_with_language.ipynb", "ipynb", "https://github.com/google-deepmind/educational"),
 ("deepmind_generative_models", "Generative Models", "Google DeepMind", "google-deepmind/educational/master/colabs/introductory/generative_models.ipynb", "ipynb", "https://github.com/google-deepmind/educational"),
 ("deepmind_reinforcement_learning", "Basics of Reinforcement Learning", "Google DeepMind", "google-deepmind/educational/master/colabs/introductory/reinforcement_learning.ipynb", "ipynb", "https://github.com/google-deepmind/educational"),
]

def clean_rst(t):
    t = re.sub(r"^\.\. (currentmodule|toctree|include|only|raw|image|figure|_[\w\-]+:|plot|rubric|versionadded|versionchanged|sectionauthor|module|testsetup|doctest|topic|dropdown|prompt)\b[^\n]*(\n(?:[ \t]+[^\n]*|)\n?)*", "", t, flags=re.M)
    t = re.sub(r":(?:class|func|meth|ref|doc|mod|obj|term|math|attr|issue|user)\:`~?([^`<]*?)(?:\s*<[^>]*>)?`", r"\1", t)
    t = re.sub(r"^\.\. _[^\n]*$", "", t, flags=re.M)          # link targets / labels
    t = re.sub(r"`([^`<]+?)\s*<https?://[^>]*>`_*", r"\1", t)  # `text <url>`_ -> text
    t = re.sub(r"(\w+) <https?://[^>]*>", r"\1", t)
    t = re.sub(r"^\.\. [\w\-]+::.*$", "", t, flags=re.M)
    t = re.sub(r"^[=\-~\^\"'`#\*\+]{4,}\s*$", "", t, flags=re.M)
    t = re.sub(r"`([^`]+)`_+", r"\1", t).replace("``", "`")
    return t

def clean_ipynb(t):
    nb, parts = json.loads(t), []
    for c in nb.get("cells", []):
        src = "".join(c.get("source", []))
        if not src.strip(): continue
        parts.append(src if c["cell_type"] == "markdown" else "Code example:\n" + src)
    return "\n\n".join(parts)

def clean_md(t):
    t = re.sub(r"<[^>]+>", "", t)                      # html tags
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)          # images
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)      # links -> text
    t = re.sub(r"^(import|from) .*$", "", t, flags=re.M)
    return t

def clean(t, fmt):
    t = clean_rst(t) if fmt == "rst" else clean_md(clean_ipynb(t) if fmt == "ipynb" else t)
    t = re.sub(r"[ \t]+\n", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"

def main():
    RAW.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    rows, failed = [], []
    for name, title, pub, path, fmt, url in DOCS:
        r = requests.get(GH + path, timeout=60)
        if r.status_code != 200:
            failed.append((name, r.status_code)); print("FAILED", name, r.status_code); continue
        (RAW / f"{name}.{fmt}").write_text(r.text, encoding="utf-8")
        text = clean(r.text, fmt)
        (OUT / f"{name}.txt").write_text(f"{title}\nSource: {pub} - {url}\n\n{text}", encoding="utf-8")
        rows.append([name + ".txt", title, pub, url, len(text.split())]); print(f"ok {name:40s} {len(text.split()):6d} words")
    with open(ROOT / "data" / "sources.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["file", "title", "publisher", "source_url", "words"]); w.writerows(rows)
    print(f"\n{len(rows)} documents saved, {len(failed)} failed: {failed}")

if __name__ == "__main__":
    main()
