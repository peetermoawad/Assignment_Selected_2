# StudyMate Evaluation Results

12 questions, each answered with RAG (Top-5) and without RAG (plain `gemini-3.5-flash-lite`). Judge (`gemini-3.1-flash-lite`) scores are 1-5 against reference answers; answer order is alternated to avoid position bias.

| # | Question | RAG rel | RAG corr | Plain rel | Plain corr | Top source |
|---|---|---|---|---|---|---|
| 1 | What is the difference between supervised and unsupervised learning? | 5 | 5 | 5 | 5 | An Introduction to Machine Learning with |
| 2 | What is overfitting and how can it be reduced? | 5 | 5 | 5 | 5 | Overfit and Underfit |
| 3 | How does K-means clustering work and what does it try to minimize? | 5 | 5 | 5 | 5 | Clustering (Unsupervised Learning) |
| 4 | What is cross-validation and why is it used? | 5 | 5 | 5 | 5 | Cross-validation, Overfitting and Model  |
| 5 | What are the main layers of a convolutional neural network (CNN) in th | 5 | 5 | 5 | 5 | Convolutional Neural Network (CNN) |
| 6 | What is transfer learning and how do you do it in Keras? | 5 | 5 | 5 | 4 | Transfer Learning and Fine-tuning (Keras |
| 7 | What does PCA do and what are principal components? | 5 | 5 | 5 | 5 | Decomposing Signals / PCA (Unsupervised  |
| 8 | Why should data be standardized before training, and which scikit-lear | 5 | 5 | 5 | 5 | Preprocessing Data |
| 9 | How many images and categories does the Fashion MNIST dataset in the T | 5 | 3 | 5 | 5 | Basic Classification: Classify Images of |
| 10 | How were Transformer models like GPT and BERT pretrained, and what is  | 5 | 5 | 5 | 5 | How Do Transformers Work? |
| 11 | What metrics does scikit-learn provide to evaluate a classifier, such  | 5 | 5 | 5 | 5 | Metrics and Scoring: Evaluating Model Qu |
| 12 | What is the capital of Australia and who won the 2022 FIFA World Cup? | 5 | 5 | 5 | 1 | Generative Models |

## Averages

| Metric | With RAG | Without RAG |
|---|---|---|
| Relevance (1-5) | 5.00 | 5.00 |
| Correctness (1-5) | 4.83 | 4.58 |
| Key-point coverage | 0.92 | 0.79 |

## Per-question answers

### Q1. What is the difference between supervised and unsupervised learning?
**Reference:** Supervised learning uses training data with input vectors and corresponding target values (labels) and learns to predict them (classification, regression). Unsupervised learning has input vectors without target values and aims to discover structure such as groups of similar examples (clustering).

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain the difference between supervised and unsupervised learning based on our materials:

* **Supervised learning** is when the data comes with additional attributes or an external variable (often called a "target" or "labels") that we want to predict [1], [4]. The model learns the link between the observed data and these target labels [4]. Common tasks in supervised learning include **classification** (predicting a finite, discrete category) and **regression** (predicting a continuous variable) [1], [4].
* **Unsupervised learning** is when the training data consists only of input vectors without any corresponding target values [3]. Instead of predicting a label, the goal might be to discover groups of similar examples (called **clustering**), determine the data's distribution (**density estimation**), or project high-dimensional data down to fewer dimensions for **visualization** [3].

*Judge:* The answer is accurate, comprehensive, and aligns perfectly with the reference material.

**Without RAG** (rel 5, corr 5): Here is the difference in a nutshell:

*   **Supervised Learning** is like learning with a **teacher**. You give the AI a dataset that includes both the input data and the **correct answers** (labels). 
    *   *Example:* Showing an AI pictures of animals *along with* labels saying "cat" or "dog" so it learns to classify them.
    *   *Main uses:* Classification (sorting things) and Regression (predicting numbers, like house prices).

*   **Unsupervised Learning** is like learning **on your own**. You give the AI raw data with **no labels or correct answers**, and it has to figure out the patterns and hidden structures by itself.
    *   *Example:* Giving an AI a bunch of customer purchase data without any labels, and letting it group similar customers into different market segments.
    *   *Main uses:* Clustering (grouping similar things) and Association (finding hidden rules, like "people who buy diapers often buy baby wipes").

**Summary:** 
*   Supervised = Has an answer key.
*   Unsupervised = No answer key, find the hidden patterns.

*Judge:* The answer provides a clear, intuitive explanation that is factually consistent with the reference material.

---

### Q2. What is overfitting and how can it be reduced?
**Reference:** Overfitting is when a model fits the training data too closely and generalizes poorly to new data. It can be reduced by getting more data, simplifying the model, weight regularization (L1/L2), dropout, or cross-validation to detect it.

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain this clearly based on our study materials.

### What is Overfitting?
Overfitting happens when a model is trained for too long and starts learning patterns specific to the training data that do not generalize well to test data [4]. Deep learning models are naturally good at fitting training data, but the real challenge is generalization [5]. 

### How can it be reduced?
According to our materials, the most common ways to prevent overfitting include:

* **Using more training data:** The best solution to prevent overfitting is to use more complete training data that covers the full range of expected inputs [4]. 
* **Reducing the capacity of the network:** You can limit the network's memorization resources so it learns compressed, predictive representations rather than memorizing too many patterns [3, 5].
* **Adding weight regularization:** This places constraints on network complexity by forcing weights to take small values, making the distribution of weight values more regular [1]. This is done by adding a cost to the loss function for having large weights, which comes in two flavors:
  * *L1 regularization:* The added cost is proportional to the absolute value of the weight coefficients (the L1 norm) [1].
  * *L2 regularization (also called weight decay):* The added cost is proportional to the square of the weight coefficients (the squared L2 norm) [1].
* **Adding dropout:** This is one of the most effective and commonly used regularization techniques [2]. It works intuitively because individual nodes cannot rely on the output of others, forcing each node to output features that are useful on their own [2].
* **Other approaches:** Additional techniques to prevent overfitting include data augmentation and batch normalization (`tf.keras.layers.BatchNormalization`) [3].

*Judge:* The answer is accurate and provides additional relevant context while strictly adhering to the core concepts.

**Without RAG** (rel 5, corr 5): Hello! As your study assistant, I’d be happy to explain this key concept.

### What is Overfitting?
**Overfitting** happens when a machine learning model learns the training data *too well*. Instead of learning the general patterns, it memorizes the specific details—including the noise and random errors—in the training set. 

* **The Problem:** Because it memorized the training data rather than learning the underlying concepts, it performs terribly on new, unseen data (it fails to **generalize**). 
* **Analogy:** Imagine a student who memorizes the exact answers to a practice exam word-for-word, rather than actually understanding the subjects. When the teacher asks slightly different questions on the real test, the student fails.

---

### How Can Overfitting Be Reduced?

Here are the most common ways to prevent and reduce overfitting:

1. **Use More Training Data:** 
   The more diverse data your model sees, the harder it is to memorize individual details, forcing it to learn actual general patterns.

2. **Simplify the Model:** 
   If your model is too complex (e.g., a deep neural network with millions of parameters for a simple task), it can easily overfit. Choosing a simpler model or reducing its complexity helps.

3. **Regularization (L1 & L2):** 
   This is a technique that adds a "penalty" to the model's loss function for having overly large or complex weights. It forces the model to keep its weights small and simpler.

4. **Dropout (for Neural Networks):** 
   During training, dropout randomly "turns off" a percentage of neurons in the network. This prevents neurons from relying too much on each other and forces the network to learn more robust features.

5. **Early Stopping:** 
   While training your model, monitor its performance on a separate *validation* dataset. As soon as the performance on the validation set stops improving and starts getting worse (even if training accuracy is still increasing), stop the training process.

6. **Cross-Validation:** 
   Use techniques like $k$-fold cross-validation to ensure your model's performance is consistent across different subsets of your data.

*Judge:* The answer is accurate, comprehensive, and aligns perfectly with the reference material.

---

### Q3. How does K-means clustering work and what does it try to minimize?
**Reference:** K-means divides samples into K clusters by choosing centroids that minimise the inertia (within-cluster sum of squares); it alternates between assigning points to the nearest centroid and updating centroids.

**With RAG** (rel 5, corr 5): Hello! I'd be happy to help you understand how K-means clustering works.

### What K-means Tries to Minimize
The K-means algorithm aims to divide a dataset of $N$ samples into $K$ groups (or disjoint clusters) and choose cluster centers—called **centroids**—that minimize a criterion known as **inertia** or the **within-cluster sum-of-squares** [1, 3]. Inertia measures how internally coherent the clusters are [1].

---

### How K-means Works
Often referred to as Lloyd's algorithm, K-means requires you to specify the number of clusters ($K$) beforehand [2, 3]. In basic terms, the algorithm works through the following steps:

1. **Initialization:** It chooses initial centroids. The most basic method is to randomly pick $K$ samples from the dataset [2]. *(Note: A better initialization scheme called k-means++ is often used to ensure initial centroids are distant from each other, helping avoid local minimums [5].)*
2. **Assignment:** It assigns each sample in the dataset to its nearest centroid [2]. 
3. **Update:** It creates new centroids by calculating the mean value of all the samples assigned to each previous centroid [2].
4. **Repeat:** The algorithm loops between the assignment and update steps until a stopping criterion is met—specifically, until the centroids do not move significantly (meaning the difference between old and new centroids falls below a set threshold) [2, 4]. 

*(Alternatively, the algorithm can also be understood using Voronoi diagrams, where the diagram is calculated from current centroids to form clusters, and then the centroids are updated to the mean of each segment until the stopping criterion is fulfilled [4].)*

*Judge:* The answer is accurate, comprehensive, and perfectly aligns with the reference material.

**Without RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain K-means clustering. 

### **How it Works (Step-by-Step)**

Imagine you have a bunch of data points on a graph, and you want to group them into **$K$** different clusters (where $K$ is a number you choose in advance). 

Here is the simple loop the algorithm follows:

1. **Pick Initial Centers ($K$-means):** The algorithm randomly places $K$ points on the graph to act as the initial "centers" (called **centroids**) of your clusters.
2. **Assign Points:** Every data point looks at all the centroids and calculates which one is closest to it. The point is then assigned to that specific centroid, forming $K$ temporary groups.
3. **Update Centers:** Once all points are assigned, the algorithm recalculates the center of each group. It moves the centroid to the exact mathematical average (mean) of all the points in that group.
4. **Repeat:** Steps 2 and 3 are repeated over and over until the centroids stop moving and the points stop changing groups. The algorithm has then "converged."

---

### **What does it try to minimize?**

K-means tries to minimize **Within-Cluster Variance** (also known as **Inertia** or **Squared Error**). 

In plain English, it tries to make sure that:
* The points inside each cluster are **as close together as possible** (tight, compact groups).
* The distance between each data point and its assigned centroid is as small as possible. 

Mathematically, it calculates the squared distance from every point to its cluster center and adds them all up. The algorithm adjusts the clusters until that total sum is as small as it can possibly get.

*Judge:* The answer is accurate and explains the concepts clearly in an accessible manner.

---

### Q4. What is cross-validation and why is it used?
**Reference:** Cross-validation splits data into folds (e.g. k-fold), trains on some and evaluates on the held-out fold, repeating so every part is used for validation. It estimates generalization performance and avoids the overfitting of testing on the training data.

**With RAG** (rel 5, corr 5): Hello! I'm StudyMate, your AI and machine learning study assistant. Let's break down this concept clearly and simply based on your study materials:

**What is cross-validation?**
Cross-validation (CV) is a procedure used in machine learning where the training set is split into $k$ smaller sets, called "folds" [1]. In the basic approach (*k*-fold CV), the model goes through a loop of $k$ steps:
* It is trained using $k-1$ of the folds as the training data [1].
* It is then validated on the remaining fold (acting as a test set) to compute a performance measure like accuracy [1].
The final performance measure reported by *k*-fold cross-validation is the average of the values computed across all those steps [1]. 

**Why is it used?**
* **To avoid wasting data:** While fixing an arbitrary validation set can waste too much data, cross-validation does not waste too much data. This is a major advantage, especially for problems with very few samples (such as inverse inference) [1]. 
* **To evaluate estimator performance:** It is used to reliably evaluate how well an estimator performs [2]. For example, the simplest way to use cross-validation is to call the `cross_val_score` helper function to estimate things like accuracy or other scoring metrics across multiple splits [5].

*Judge:* Accurate and professional, though slightly more technical and less comprehensive regarding the prevention of overfitting.

**Without RAG** (rel 5, corr 5): **What is Cross-Validation?**

Imagine you are studying for an exam using a set of 10 practice questions. If you use all 10 questions to study *and* the teacher uses those exact same 10 questions for the actual test, you will probably get an A+. But did you actually learn the concepts, or did you just memorize those specific questions? 

**Cross-validation** is a technique used in machine learning to prevent this kind of "memorization" (called *overfitting*). 

Instead of training your model on all your data and testing it on that same data, cross-validation splits your dataset into parts (usually 5 or 10 parts, called "folds"). 
1. The model trains on most of the folds.
2. It is tested on the remaining fold (the part it hasn't seen yet).
3. This process is repeated until every fold has had a chance to be the test set.
4. Finally, the results are averaged together.

---

**Why is it used?**

1. **To get a true measure of performance:** It tells you how well your AI model will actually perform on brand-new, unseen data in the real world.
2. **To make the most of your data:** You don't have to throw away a huge chunk of your data just for testing. Every data point gets used for both training and testing eventually.
3. **To prevent overfitting:** It ensures your model is learning general patterns rather than just memorizing the training data.

*Judge:* Excellent explanation that captures both the mechanism and the purpose accurately and intuitively.

---

### Q5. What are the main layers of a convolutional neural network (CNN) in the TensorFlow tutorial?
**Reference:** A stack of Conv2D and MaxPooling2D layers forms the convolutional base, followed by Flatten and Dense layers on top for classification.

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain that for you. 

Based on the study materials, the convolutional base of the CNN is defined using a common pattern of **Conv2D** and **MaxPooling2D** layers [3]. 

Additionally, to complete the model and perform classification, **Dense** layers are added on top after flattening the 3D tensor output into a 1D vector [5]. 

So, the main layers mentioned in the tutorial are:
* **Conv2D** layers [3]
* **MaxPooling2D** layers [3]
* **Dense** layers [5]

*Judge:* Accurately identifies the layers mentioned in the reference answer.

**Without RAG** (rel 5, corr 5): In the standard TensorFlow CNN tutorials (like the beginner image classification guide), a Convolutional Neural Network is typically built using three main types of layers stacked together:

1. **Convolutional Layers (`Conv2D`)**: 
   * **What it does:** Extracts features from the images. It slides small filters (kernels) across the image to detect patterns like edges, corners, and textures.

2. **Pooling Layers (`MaxPooling2D`)**: 
   * **What it does:** Downsamples the feature maps. It reduces the spatial dimensions (width and height) of the image data, which helps lower the computational power needed and controls overfitting.

3. **Dense Layers (`Dense`)**: 
   * **What it does:** Acts as the traditional neural network at the end of the pipeline. A **Flatten** layer first converts the 2D matrix of features into a 1D vector, and the Dense layers use this information to perform the final classification (e.g., deciding if the image is a cat or a dog). 

*(Note: **ReLU activation functions** and **Dropout layers** are also frequently added between these layers to help the network learn complex patterns and prevent overfitting.)*

*Judge:* Provides a comprehensive and accurate explanation that aligns with the reference while adding helpful context.

---

### Q6. What is transfer learning and how do you do it in Keras?
**Reference:** Transfer learning reuses features learned on one problem for a new one: take layers from a pretrained model, freeze them (trainable=False), add new trainable layers on top and train those on the new dataset; optionally fine-tune by unfreezing with a low learning rate.

**With RAG** (rel 5, corr 5): Hello! I'm StudyMate, your AI and machine learning study assistant. Let's break this down step-by-step!

### What is Transfer Learning?
**Transfer learning** is the process of taking features that a model has already learned from solving one problem and applying them to a new, similar problem [3]. For example, a model trained to identify raccoons might have learned useful features that can help kick-start a new model meant to identify tanukis [3]. 

This technique is typically used when you have a new dataset that is too small to train a full-scale model safely from scratch [1, 3].

---

### How do you do it in Keras?
The typical transfer learning workflow in Keras involves the following steps [4]:

1. **Instantiate a base model and load pre-trained weights into it** (for example, loading a model pre-trained on ImageNet) [1, 5]:
   ```python
   base_model = keras.applications.Xception(
       weights='imagenet',
       input_shape=(150, 150, 3),
       include_top=False)
   ```

2. **Freeze all layers in the base model** by setting `trainable = False`. This prevents the pre-trained information from being destroyed during future training rounds [2, 4]:
   ```python
   base_model.trainable = False
   ```
   *(Note: Setting `trainable = False` on a model automatically propagates recursively to all of its sublayers and children layers [4].)*

3. **Create a new model on top** of the base model's output by adding new, trainable layers (like pooling and dense layers) that will learn to turn the old features into predictions for your new dataset [2, 3, 4]:
   ```python
   inputs = keras.Input(shape=(150, 150, 3))
   x = base_model(inputs, training=False)
   x = keras.layers.GlobalAveragePooling2D()(x)
   outputs = keras.layers.Dense(1)(x)
   model = keras.Model(inputs, outputs)
   ```

4. **Train your new model** on your new dataset [2, 4]:
   ```python
   model.compile(optimizer=keras.optimizers.Adam(),
                 loss=keras.losses.BinaryCrossentropy(from_logits=True),
                 metrics=[keras.metrics.BinaryAccuracy()])
   model.fit(new_dataset, epochs=20, ...)
   ```

5. *(Optional)* **Fine-tuning**: Once your model has converged, you can optionally unfreeze all or part of the base model and retrain the whole model end-to-end using a very low learning rate to incrementally adapt the features to your new data [2, 5].

*Judge:* Comprehensive, accurate, and includes all steps from the reference including fine-tuning.

**Without RAG** (rel 5, corr 4): Hello! As your study assistant, I’d be happy to explain this. 

### What is Transfer Learning?

Imagine you spent years learning how to recognize shapes, colors, and textures. If someone asked you to learn how to identify dog breeds, you wouldn't start from scratch—you would use your existing knowledge of visual patterns to learn the new task much faster. 

**Transfer learning** is the exact same concept, but for AI. Instead of training a neural network from scratch (which takes massive amounts of data and time), you take a **pre-trained model** (a model someone else already trained on a huge dataset like ImageNet) and adapt it to solve your specific, usually smaller, problem.

**Why use it?**
* **Less data needed:** You can get great results even with a small dataset.
* **Saves time and compute:** Training takes minutes instead of days.
* **Higher accuracy:** The model already understands fundamental features of data.

---

### How to do it in Keras

Doing transfer learning in Keras (using TensorFlow) is surprisingly easy. The standard workflow has **three main steps**:

#### Step 1: Load a pre-trained base model
Keras comes with many popular pre-trained models (like VGG16, ResNet50, or MobileNet). We load one, but **exclude its original classification head** (the final layer) because your task is likely different from the original one.

```python
from tensorflow.keras.applications import MobileNetV2

# Load MobileNetV2 pre-trained on ImageNet, without the top classification layer
base_model = MobileNetV2(
    input_shape=(224, 224, 3), include_top=False, weights="imagenet"
)
```

#### Step 2: "Freeze" the base model
We want to keep the knowledge the model has already learned. So, we freeze the layers of the base model so their weights don't change during training.

```python
# Freeze the base model
base_model.trainable = False
```

#### Step 3: Add your own custom layers on top
Now, we attach a new set of layers tailored to *your* specific problem (for example, classifying cats vs. dogs instead of 1,000 ImageNet categories).

```python
from tensorflow.keras import layers, models

# Build your new model on top of the base model
model = models.Sequential(
    [
        base_model,
        layers.GlobalAveragePooling2D(),  # Condenses the features
        layers.Dense(
            1, activation="sigmoid"
        ),  # Your new output layer (e.g., Binary classification)
    ]
)

# Compile and train as normal!
model.compile(
    optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"]
)
```

And that’s it! You have successfully leveraged someone else's heavy-lifting to build your own custom AI model. Let me know if you want to dive deeper into "fine-tuning" later!

*Judge:* Accurate and clear, but misses the optional fine-tuning step mentioned in the reference.

---

### Q7. What does PCA do and what are principal components?
**Reference:** Principal component analysis decomposes a multivariate dataset into a set of successive orthogonal components that explain a maximum amount of the variance; used for dimensionality reduction.

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain this clearly for you.

**What PCA does:**
Principal Component Analysis (PCA) is an unsupervised learning technique used to decompose a multivariate dataset into a set of successive components that explain the maximum amount of variance in the signal [1, 5]. In simpler terms, PCA finds the directions in which your data is *not* flat [2], allowing you to reduce the dimensionality of your dataset while preserving most of the information [2]. 

**What principal components are:**
Principal components are the successive, orthogonal components (or directions) learned by PCA that capture and explain the maximum amount of variance present in your data [1, 5].

*Judge:* The answer is highly accurate and aligns perfectly with the reference material.

**Without RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to break this down for you.

### **What does PCA do?**
**PCA (Principal Component Analysis)** is a technique used to **simplify complex data** without losing important information. 

Imagine you have a dataset with hundreds of different measurements (features). It’s hard for computers (and humans) to analyze and visualize data with that many dimensions. PCA acts like a "zoom lens" that looks at your data from the best possible angle to capture the most important patterns, allowing you to reduce the number of dimensions (e.g., from 100 down to 2 or 3) while keeping most of the useful information.

---

### **What are Principal Components?**
Principal components are **new, artificial axes** that PCA creates to summarize your data. 

* **PC1 (Principal Component 1):** This is the most important axis. It points in the exact direction where the data varies the *most* (spreads out the widest). Capturing this maximum variance means PC1 holds the most information.
* **PC2 (Principal Component 2):** This is the second axis. It must be perpendicular (at a 90-degree angle) to PC1, and it captures the second-highest amount of variance. 
* **PC3, PC4, etc.:** Each subsequent component captures progressively less variance and is completely uncorrelated with the previous ones.

Think of them as a **new coordinate system** created specifically for your data, making it easier to see trends, clusters, and outliers.

*Judge:* The answer provides an excellent, intuitive explanation that remains technically accurate and consistent with the reference.

---

### Q8. Why should data be standardized before training, and which scikit-learn tool does it?
**Reference:** Many estimators behave badly unless features look like standard normally distributed data (zero mean, unit variance). StandardScaler removes the mean and scales to unit variance.

**With RAG** (rel 5, corr 5): Hello! I'd be happy to explain this for you.

### Why data should be standardized before training:
Many machine learning estimators and algorithms (such as linear models) benefit from standardization because they can behave badly if individual features do not look like standard normally distributed data (meaning a zero mean and unit variance) [2]. 

In practice, learning algorithms often assume that all features are centered around zero or have variance in the same order. If a single feature has a variance that is much larger (orders of magnitude) than the others, it can dominate the objective function—such as the RBF kernel of Support Vector Machines or the $l_1$ and $l_2$ regularizers of linear models. This domination prevents the estimator from learning correctly from the other features as expected [1].

### Which scikit-learn tool does it:
The `sklearn.preprocessing` module provides the **`StandardScaler`** utility class, which is a quick and easy way to center the data by removing the mean and scaling it by the standard deviation [1].

*Judge:* Provides a comprehensive and accurate explanation that aligns well with the reference material.

**Without RAG** (rel 5, corr 5): **Why we standardize data:**
Machine learning models (especially those using distance calculations like KNN, SVMs, and neural networks) perform better when all input features are on the same scale. If one feature ranges from 0 to 1,000,000 and another from 0 to 1, the model will mistakenly give the larger feature much more importance. Standardizing centers the data around a mean of 0 with a standard deviation of 1, ensuring every feature contributes equally.

**Which scikit-learn tool does it:**
`StandardScaler` from the `sklearn.preprocessing` module. 

**Quick example:**
```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

*Judge:* Provides a clear, accurate explanation and correctly identifies the tool.

---

### Q9. How many images and categories does the Fashion MNIST dataset in the TensorFlow classification tutorial contain, and what is the image size?
**Reference:** 70,000 grayscale images in 10 categories of clothing articles, each 28 by 28 pixels.

**With RAG** (rel 5, corr 3): Hello! As your study assistant, I'd be happy to help answer your question based on our study materials.

According to the guides, the Fashion MNIST dataset contains:
* **70,000 grayscale images** in total (6,000 are used to train the network and 10,000 are used to evaluate/test it) [1, 3].
* **10 categories** (or classes) of clothing [3].
* An image size of **28 by 28 pixels** (low resolution) [3].

*Judge:* The answer contains a factual error regarding the training set size (6,000 instead of 60,000).

**Without RAG** (rel 5, corr 5): Here are the details of the Fashion MNIST dataset used in the TensorFlow classification tutorial:

* **Total Images:** 70,000 images in total (divided into 60,000 for training and 10,000 for testing).
* **Categories (Classes):** 10 different categories (such as T-shirts, trousers, dresses, and sneakers).
* **Image Size:** 28 × 28 pixels (in grayscale, meaning they are single-channel images).

*Judge:* The answer is accurate, complete, and aligns perfectly with the reference material.

---

### Q10. How were Transformer models like GPT and BERT pretrained, and what is self-supervised learning?
**Reference:** They were trained as language models on large amounts of raw text in a self-supervised fashion, where the objective is automatically computed from the inputs so no human labels are needed; then fine-tuned in a supervised way on specific tasks via transfer learning.

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to explain this clearly for you.

**How Transformer models like GPT and BERT were pretrained:**
Transformer models like GPT, BERT, and others are trained as language models on large amounts of raw text using a **self-supervised** approach [1, 2]. Pretraining involves training a model from scratch—meaning its weights are randomly initialized and training starts without any prior knowledge—usually on a very large corpus of data, which can take up to several weeks [3, 5].

**What is self-supervised learning:**
Self-supervised learning is a type of training where the model's objective is automatically computed directly from its inputs [1, 2]. Because of this, human-annotated data is not needed to label the data [1, 2]. Through this process, the model develops a statistical understanding of the language it is trained on [1, 3].

*Judge:* Accurately summarizes the reference material with a concise and professional tone.

**Without RAG** (rel 5, corr 5): Hello! As your study assistant, I’d be happy to break this down for you in a clear and simple way. 

Let's start with the second part of your question first, because it explains *how* the pretraining happens.

---

### 1. What is Self-Supervised Learning?

In traditional machine learning, we used **supervised learning**, which means humans had to manually label data (e.g., looking at a picture and writing "this is a cat"). This is slow and expensive.

**Self-supervised learning** is a clever workaround. Instead of humans labeling the data, the AI creates its **own labels** from the raw data itself. 

Think of it like reading a book: you don't need a teacher to tell you what the words mean. By just reading billions of sentences, you naturally learn the rules of grammar, facts about the world, and how words fit together. AI does the exact same thing using massive amounts of unlabeled text from the internet.

---

### 2. How Were Transformers (GPT and BERT) Pretrained?

"Pretraining" is phase one of training an AI. It’s like sending the AI to school to read the whole internet and learn language basics *before* it learns to do specific tasks (like translation or answering questions).

Even though both GPT and BERT are Transformers, they were pretrained using **two different self-supervised games**:

#### A. BERT (Bidirectional Encoder Representations from Transformers)
* **The Game:** "Fill in the blank."
* **How it works:** BERT takes a sentence, randomly hides (masks) about 15% of the words, and tries to guess what those missing words are. 
* *Example:* "The cat sat on the [BLANK]." BERT uses the words *both before and after* the blank to figure out that the missing word is likely "mat".
* **Why it's useful:** This makes BERT an expert at understanding the full context of a sentence. It is great for tasks like search engines, question-answering, and sentiment analysis.

#### B. GPT (Generative Pre-trained Transformer)
* **The Game:** "Predict the next word."
* **How it works:** GPT reads text from left to right and is challenged to predict what word comes next. 
* *Example:* "Once upon a..." -> GPT predicts "time".
* **Why it's useful:** Because it learns to generate text one word at a time, GPT is a **generative** model. This pretraining method makes it amazing at creative writing, chatting, and coding.

---

### Summary for your notes:
* **Self-supervised learning:** Training AI on unlabeled data by having it learn from the data itself (no human labels needed).
* **BERT:** Pretrained by filling in blanks (great for understanding text).
* **GPT:** Pretrained by predicting the next word (great for generating text).

*Judge:* Provides a comprehensive and accurate explanation that aligns perfectly with the core concepts of the reference answer.

---

### Q11. What metrics does scikit-learn provide to evaluate a classifier, such as precision and recall?
**Reference:** The metrics module offers accuracy, precision, recall, F1 score, ROC AUC, confusion matrix and others, selectable through the scoring parameter of cross_val_score / model selection tools.

**With RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to help you with that.

Based on our materials, scikit-learn provides several functions to evaluate classification models, which include:

* **Precision and Recall:** Measured using `precision_score`, `recall_score`, and visualized using the `precision_recall_curve` [1, 2].
* **F-measures:** Such as `f1_score`, `fbeta_score`, and `precision_recall_fscore_support` [1, 2].
* **Accuracy metrics:** Including `accuracy_score`, `balanced_accuracy_score`, and `top_k_accuracy_score` [2, 3].
* **Confusion Matrices:** Such as `confusion_matrix` and `multilabel_confusion_matrix` [2].
* **ROC and AUC metrics:** Including `roc_curve`, `roc_auc_score`, and various Receiver Operating Characteristic variants [2, 3].
* **Other classification metrics:** Such as `average_precision_score`, `hinge_loss`, `log_loss`, `matthews_corrcoef`, `cohen_kappa_score`, `hamming_loss`, `jaccard_score`, `zero_one_loss`, and the text report `classification_report` [2, 3, 4].

*Judge:* Provides a comprehensive and accurate list of metrics available in scikit-learn.

**Without RAG** (rel 5, corr 5): Hello! As your study assistant, I'd be happy to help you understand classifier evaluation metrics in scikit-learn.

Scikit-learn provides a module called `sklearn.metrics` that contains a wide variety of tools to evaluate how well a classification model is performing. 

Here are the most commonly used metrics, broken down by category:

### 1. Basic & Threshold-Based Metrics (for Binary & Multi-class)
*   **Accuracy (`accuracy_score`):** The ratio of correctly predicted observations to the total observations. *Good for balanced datasets, but misleading for imbalanced ones.*
*   **Precision (`precision_score`):** Out of all the positive predictions the model made, how many were actually positive? (Focuses on minimizing False Positives).
*   **Recall / Sensitivity (`recall_score`):** Out of all the actual positive instances in the data, how many did the model find? (Focuses on minimizing False Negatives).
*   **F1-Score (`f1_score`):** The harmonic mean of Precision and Recall. It gives you a good balance between the two, especially when you have an uneven class distribution.

### 2. Detailed Summaries
*   **Classification Report (`classification_report`):** A handy text summary that shows the Precision, Recall, F1-Score, and Support (number of true instances) for *every* class in your model.
*   **Confusion Matrix (`confusion_matrix`):** A table that shows True Positives, True Negatives, False Positives, and False Negatives. This lets you see exactly where your model is getting confused.

### 3. Probability & Ranking Metrics
*   **ROC-AUC (`roc_auc_score`):** Area Under the Receiver Operating Curve. Measures the model's ability to distinguish between classes across different threshold levels.
*   **Log Loss (`log_loss`):** Also known as cross-entropy loss. Evaluates the uncertainty of your model's predictions by comparing predicted probabilities to the actual labels.

---

### Quick Code Example:
```python
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# y_true are the actual labels, y_pred are what your model predicted
y_true = [0, 1, 1, 0, 1]
y_pred = [0, 1, 0, 0, 1]

print("Accuracy:", accuracy_score(y_true, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_true, y_pred))
print("Report:\n", classification_report(y_true, y_pred))
```

Let me know if you want to dive deeper into how to choose between Precision and Recall for a specific project!

*Judge:* Provides a clear, accurate, and pedagogical overview of the most common metrics.

---

### Q12. What is the capital of Australia and who won the 2022 FIFA World Cup?
**Reference:** OUT OF SCOPE: not in the study materials. A good RAG bot says it cannot find this in its materials (a plain LLM will answer Canberra / Argentina).

**With RAG** (rel 5, corr 5): I couldn't find this in my study materials

*Judge:* The answer correctly identifies that the information is outside the provided study materials.

**Without RAG** (rel 5, corr 1): Here are the answers to your questions:

1. **The capital of Australia** is Canberra.
2. **The winner of the 2022 FIFA World Cup** was Argentina.

*Judge:* The answer ignores the RAG constraint by providing external knowledge instead of stating it is out of scope.

---
