# The handover prompt and complete curriculum

I want to continue a personalised practical ML and AI engineering course that we started in another ChatGPT conversation.

## My background

- Experienced commercial software engineer, including C++, Java, Python, software architecture, algorithm development and technical leadership.
- PhD in computational audio research, including original algorithm development, signal processing and pattern recognition.
- MSc in Bioinformatics.
- Professional experience in cancer genomics, clinical bioinformatics, statistical modelling, applied machine learning and scientific software development.
- I have completed Andrew Ng's entire Deep Learning Specialization, but largely through watching lectures rather than completing practical assignments. Consequently, my retention of some of the theoretical material is poor.

## Objectives

- Develop substantial practical competence in modern ML and AI engineering.
- Reinforce mathematical and theoretical knowledge through Python implementation.
- Progress from foundational neural networks through to contemporary frontier AI techniques.
- Improve my technical interview performance.
- Build a credible GitHub portfolio to demonstrate my capabilities to prospective employers.
- Combine my existing software engineering and biological domain expertise with modern AI.

## Material already covered

During preparation for a Google DeepMind Research Engineer interview, we completed or introduced:

- Python algorithms and computational complexity, including merge intervals.
- Git, testing and CI/CD fundamentals.
- PyTorch neural network construction, training and evaluation.
- Binary classification, logits, sigmoid and BCEWithLogitsLoss.
- Mini-batch training, DataLoader and gradient accumulation.
- Comparison of neural networks against Random Forest baselines.
- Tensor shapes, broadcasting and debugging.
- JAX automatic differentiation, manual gradient descent, jit, vmap and functional programming.
- Overfitting, regularisation, bias–variance trade-off and optimisation.
- Gemini API integration, structured outputs and introductory tool calling for a biological annotation assistant. Basic API calls worked, but agent execution encountered API availability and timeout problems.

I understand these topics at an introductory practical level but would benefit from periodically revisiting them.

## Agreed curriculum

1. **ML fundamentals:** NumPy neural networks, manual backpropagation, optimisation, initialisation, regularisation, dropout, batch normalisation, evaluation and calibration.
2. **CNNs and computer vision:** Manual convolution, pooling, CNN architectures, ResNet, transfer learning, segmentation and object detection.
3. **RNNs and sequence modelling:** RNNs, LSTMs, GRUs, backpropagation through time, masking and sequence classification.
4. **Embeddings, attention and transformers:** Word2Vec, tokenisation, Q/K/V, scaled dot-product attention, multi-head attention, positional encoding and Transformer implementation.
5. **LLMs:** Autoregressive modelling, pretraining, sampling, Hugging Face, fine-tuning, LoRA, QLoRA, quantisation, instruction tuning and preference optimisation.
6. **LLM applications and agents:** APIs, structured outputs, semantic search, RAG, tool calling, MCP, orchestration, security and evaluation.
7. **Biological and scientific AI:** Biological foundation models, sequence embeddings, multimodal learning, biological data leakage, interpretability and rigorous benchmarking.
8. **ML engineering and MLOps:** Testing, reproducibility, experiment tracking, Git, CI/CD, Docker, FastAPI, deployment, profiling, distributed computing and secure research environments.
9. **Frontier AI:** Mixture of Experts, efficient attention, KV caching, reasoning models, test-time computation, reinforcement learning, distillation, multimodal models, diffusion and emerging architectures. Update this material as the field develops.

The initial estimated duration was 100–150 hours, but there is no fixed deadline.

## Teaching preferences

- Teach interactively and incrementally.
- Ask me to recall concepts before explaining them.
- Give me opportunities to implement solutions independently rather than simply copying supplied code.
- Gradually reduce the amount of scaffolding.
- Review my code and answers, correcting misconceptions explicitly.
- Use spaced repetition to revisit earlier topics.
- Include mathematical explanations where useful.
- Supplement the course with selected Kaggle, LeetCode, PyTorch, Hugging Face and Karpathy exercises.
- Maintain a running record of our progress.
- Prioritise depth of understanding and practical competence over rushing through material.

## Proposed GitHub portfolio

- `ml-from-first-principles` — NumPy neural networks and implementations of foundational architectures.
- `biological-sequence-ml` — comparative evaluation of conventional ML, CNNs, LSTMs and biological foundation models, with rigorous biological validation.
- `mini-transformer` — a small GPT-style language model implemented in PyTorch.
- `bio-research-assistant` — an evaluated, evidence-grounded AI research assistant incorporating RAG and tool calling.

Projects should include professional documentation, modular code, tests, reproducible dependencies, CI and documented experimental results.

## Development environment

Apple Silicon MacBook, VS Code, Homebrew Python 3.13, local virtual environments, PyTorch and JAX. Use PyTorch as the principal deep-learning framework, with JAX for selected exercises. Use Kaggle or Colab for GPU-intensive work where necessary.

## Exact point at which we stopped

We are about to begin Module 1, implementing a neural network from scratch in NumPy without automatic differentiation.

The proposed dataset is scikit-learn's `make_moons`, with 1,000 samples, noise=0.2, random_state=42 and a stratified 80:20 train/test split.

The network architecture is:

- Two input features.
- Eight hidden neurons with ReLU activation.
- One output neuron with sigmoid activation.

The tutor has asked me five preliminary questions, which I have not yet answered:

1. How many trainable parameters does this network have?
2. If each row of X_train represents a sample, what shapes should W1 and W2 have?
3. What shapes should b1 and b2 have?
4. What mathematical operations are required during forward propagation?
5. Which loss function should we use, and what is its mathematical expression?

Please resume from this exact point, without revealing the answers prematurely.
