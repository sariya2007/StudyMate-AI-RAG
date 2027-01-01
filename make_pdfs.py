from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

CH = {
"Introduction to AI": [
 "Artificial Intelligence (AI) is the field of building computer systems that perform tasks needing human intelligence, such as reasoning, learning and understanding language. The term was introduced for the 1956 Dartmouth workshop.",
 "Narrow AI is designed for one task, for example spam filtering or face recognition. General AI would handle any intellectual task a human can; it does not yet exist.",
 "An intelligent agent perceives its environment through sensors and acts on it through actuators. A rational agent chooses actions that maximize its expected performance."],
"Machine Learning": [
 "Machine Learning is a branch of AI where systems learn patterns from data instead of following hand-written rules.",
 "Supervised learning uses labeled data for classification and regression. Unsupervised learning finds structure in unlabeled data, such as clustering. Reinforcement learning trains an agent using rewards and penalties.",
 "Overfitting happens when a model memorizes training data and performs poorly on new data. It can be reduced with more data, regularization and cross-validation."],
"Neural Networks": [
 "A neural network consists of layers of connected neurons: an input layer, one or more hidden layers and an output layer. Each neuron computes a weighted sum of inputs, adds a bias and applies an activation function.",
 "Common activation functions are ReLU, sigmoid and softmax. Without non-linear activation, stacked layers behave like a single linear model.",
 "Backpropagation computes the gradient of the loss for every weight. Gradient descent then updates the weights to reduce the loss. Deep learning uses networks with many layers."],
"Natural Language Processing": [
 "Natural Language Processing (NLP) enables computers to understand and generate human language.",
 "Tokenization splits text into smaller units called tokens. Embeddings are numeric vectors in which texts with similar meaning lie close together.",
 "The Transformer architecture, introduced in 2017, uses self-attention to relate every token to other tokens. Large Language Models are built on Transformers and can sometimes hallucinate, meaning they state false information confidently."],
"Retrieval-Augmented Generation": [
 "Retrieval-Augmented Generation (RAG) combines information retrieval with a language model so answers are grounded in real documents.",
 "Documents are split into chunks, each chunk is converted into an embedding, and the embeddings are stored. For a question, the most similar chunks are found using cosine similarity and added to the prompt.",
 "RAG reduces hallucination and allows knowledge to be updated without retraining the model. Its quality depends on chunking and retrieval."],
}
import os
os.makedirs("data", exist_ok=True)
s = getSampleStyleSheet()
for i, (title, paras) in enumerate(CH.items(), 1):
    SimpleDocTemplate(f"data/Chapter_{i}.pdf").build(
        [Paragraph(f"Chapter {i}: {title}", s["Title"])] + [Paragraph(p, s["BodyText"]) for p in paras])
