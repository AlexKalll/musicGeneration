# Neural Subgraph Matcher & Miner

## 1. What Is This Project?

This project solves a fundamental graph mining problem: **given a large graph (like a social network, biological pathway, or blockchain transaction graph), find all frequently occurring subgraph patterns and determine if a query pattern appears as a subgraph of a larger target graph.**

Think of it like this: in a city street network, certain intersection patterns (like a 4-way stop, a roundabout, or a T-junction) appear repeatedly. If you find that a specific pattern appears frequently, you can predict traffic flow, plan road improvements, or detect anomalies.

This project combines two capabilities:

- **Subgraph Matching (NeuroMatch)**: Given a query graph and a target graph, decide whether the query is a subgraph of the target. Uses neural network embeddings.
- **Subgraph Mining (SPMiner)**: Automatically discover frequently occurring subgraph patterns in a large dataset, without knowing what they look like in advance.

## 2. The Problem: Why Is This Hard?

### Subgraph Isomorphism is NP-Complete

Determining whether one graph is a subgraph of another (subgraph isomorphism) is a computationally hard problem with no known polynomial-time solution. For a target graph with N nodes, there are 2^N possible subgraphs to check. For graphs with thousands of nodes, exhaustive search is impossible.

### Traditional Approaches

Traditional graph mining tools (gSpan, FSG, GASTON) use combinatorial enumeration with pruning. They:
1. Enumerate all possible subgraph patterns of a given size
2. Check isomorphism against the database using canonical labeling
3. Prune infrequent patterns

These methods suffer from:
- **Exponential explosion**: Number of patterns grows exponentially with pattern size
- **Costly isomorphism checks**: Graph isomorphism is computationally expensive
- **No generalization**: Cannot handle unseen graphs without re-running

### The Neural Approach

This project replaces combinatorial enumeration with neural network embeddings. Instead of checking isomorphism directly, it learns a continuous vector representation for each graph such that the subgraph relationship is preserved in the embedding space. This allows:

- **Fast subgraph checking**: O(d) dot-product operations instead of NP-complete isomorphism
- **Generalization**: The model can handle unseen graphs without re-training
- **Noise tolerance**: Neural embeddings are robust to small structural variations

## 3. Core Algorithm: Order Embeddings

### The Intuition

An **order embedding** maps each graph to a point in d-dimensional space. The key property: if graph A is a subgraph of graph B, then A's embedding should be **coordinate-wise less than or equal to** B's embedding.

```
If A ⊆ B  (A is subgraph of B)
Then  f(A) ≤ f(B)  coordinate-wise
     (i.e., f_i(A) ≤ f_i(B) for every dimension i)
```

Geometrically, each graph occupies a "downward-closed region" in the embedding space. A is a subgraph of B iff B's embedding dominates A's embedding in every coordinate.

### Training Objective

The model is trained with positive pairs (where A is truly a subgraph of B) and negative pairs (where A is not a subgraph of B).

**Margin violation** for a pair (A, B):
```
e(A,B) = Σ max(0, emb_B_i - emb_A_i)^2
       = sum over dimensions of how much emb_B exceeds emb_A, squared
```

- For **positive pairs** (A ⊆ B): Minimize e(A,B) — pull embeddings to respect the order
- For **negative pairs** (A ⊈ B): Push apart: maximize margin - e(A,B), so e(A,B) > margin

**Total loss:**
```
Loss = Σ e(A_pos, B_pos) + Σ max(0, margin - e(A_neg, B_neg))
```

### Prediction / Scoring

Given two graphs Q (query) and T (target):
```
score = Σ max(0, emb_T_i - emb_Q_i)^2
```

Low score → Q is likely a subgraph of T.
High score → Q is likely NOT a subgraph of T.

A trained binary classifier (log-softmax over this 1-dimensional score) converts it to a probability.

## 4. Graph Neural Networks (GNNs)

### What is a GNN?

A Graph Neural Network learns node representations by repeatedly **aggregating information from neighboring nodes**. After k iterations of aggregation, a node's representation captures the structure of its k-hop neighborhood.

### Message Passing Framework (PyTorch Geometric)

Each GNN layer follows this pattern:

```
For each node v:
  1. message:   Collect features from neighbors u ∈ N(v)
  2. aggregate: Combine neighbor features (sum, mean, max)
  3. update:    Combine aggregated message with node v's own features
```

### Implemented Architectures

| Architecture | Type | Key Idea |
|---|---|---|
| **GCN** | Spectral | Normalized aggregation: h_v' = ReLU(W · Σ (1/√(d_u·d_v)) · h_u) |
| **GIN** | Spatial | Graph Isomorphism Network: h_v' = MLP((1+ε)·h_v + Σ h_u). As powerful as WL graph isomorphism test. |
| **GraphSAGE** | Spatial | h_v' = W · [h_v ; mean(h_u)] — concatenates self with aggregated neighbor |
| **GAT** | Attention | Weighted aggregation with learned attention coefficients |
| **GraphConv** | Spatial | h_v' = W₁·h_v + W₂·Σ h_u |
| **GatedGraphConv** | Gated | Uses GRU-style gating on message propagation |
| **PNA** | Advanced | Principal Neighbourhood Aggregation — combines multiple aggregators (mean, std, max, min) with degree scalers |

### SkipLastGNN (Custom Architecture)

The main GNN encoder in this project:

```
h_v^{(0)} = pre_mp(x_v)   — Input projection (linear layer)
h_v^{(k+1)} = ReLU(Conv(h_v^{(k)}, aggregate_{u∈N(v)} h_u^{(k)}))
                                 — K convolutional layers
h_v = [h_v^{(0)}; h_v^{(1)}; ...; h_v^{(K)}]  — Skip connections concatenate all layers
graph_embedding = Σ_v h_v    — Global sum pooling over all nodes
```

**Skip connections**: The final node representation concatenates ALL intermediate layers, preserving information from early layers.

**Supported conv types**: GCN, GIN, SAGE, GAT, GraphConv, GatedGraphConv, PNA

### Relational GCN (R-GCN)

For graphs with typed edges (relations), R-GCN uses relation-specific weight matrices. To reduce parameters, it uses **basis decomposition**:

```
W_r = Σ_{b=1}^{B} coeff_{r,b} · basis_b
```

Each relation's weight matrix is a linear combination of B shared basis matrices. This prevents overfitting when there are many relation types.

**Message passing for R-GCN:**
```
message(u, r, v) = W_r · h_u
    where r is the relation type of edge (u,v)
h_v' = ReLU(W_self · h_v + Σ_r Σ_{u∈N_r(v)} W_r · h_u)
```

### Feature Augmentation

Raw node features are augmented with structural features before being fed to the GNN:

1. **Degree features**: One-hot encoding of node degree (capped at 10)
2. **Betweenness centrality**: How central/influential a node is
3. **Shortest path lengths**: Average distance to other nodes
4. **PageRank**: PageRank scores
5. **Clustering coefficient**: How interconnected a node's neighbors are
6. **Motif counts**: ORCA orbit counts (73-dimensional structural fingerprint)
7. **Label features**: One-hot encoding of node/edge type IDs
8. **Text features**: Frozen sentence-transformer embeddings of node/edge labels

## 5. The Training Pipeline

### Data Generation

**Synthetic graphs** are generated using four random graph models:

| Model | Algorithm | Properties |
|---|---|---|
| **Erdos-Renyi (ER)** | Each edge exists with probability p | Uniformly random, degree distribution is binomial |
| **Watts-Strogatz (WS)** | Rewire edges of a regular ring lattice | Small-world: high clustering, short path lengths |
| **Barabasi-Albert (BA)** | Preferential attachment | Power-law degree distribution, hubs |
| **PowerLaw Cluster** | Power-law with clustering | Heavy-tailed degree + high clustering |

**Generating training pairs**:
1. Sample a target graph from the dataset
2. Extract a connected subgraph (BFS from a random anchor node within radius k)
3. Positive pair: (subgraph, target) — the subgraph is guaranteed to be a subgraph
4. Negative pairs:
   - **Structural negatives**: Two independently sampled subgraphs
   - **Label-corrupted negatives**: Same structure, different labels
   - **Hard negatives**: Near-miss structural perturbations

### Multiprocess Training

The training loop uses N worker processes:

```
Main Process                    Worker Processes (N)
    │                                  │
    ├── Put "step" → in_queue ────────→│
    │                                  ├── Pop from in_queue
    │                                  ├── Generate batch
    │                                  ├── Forward pass (compute embeddings)
    │                                  ├── Compute order embedding loss
    │                                  ├── Backward pass
    │                                  ├── Gradient clipping
    │                                  └── Put (loss, acc) → out_queue
    │                                  │
    └── Get results ←─────────────────┘
        │
        ├── Log metrics
        ├── Periodically: validation
        └── Save checkpoint
```

### Optimization

- **Optimizer**: Adam, SGD, RMSProp, or AdaGrad (configurable)
- **Learning rate**: 1e-4 by default (tunable)
- **Gradient clipping**: Norm clipped to 1.0 to prevent explosion
- **Scheduler**: Cosine annealing, step decay, or plateau (configurable)

### Validation Metrics

| Metric | What It Measures |
|---|---|
| **Accuracy** | Fraction of correctly classified pairs |
| **Precision** | Of pairs predicted as subgraphs, how many truly are |
| **Recall** | Of true subgraph pairs, how many were detected |
| **AUROC** | Area Under ROC Curve — overall ranking quality |
| **Average Precision (AP)** | Area under precision-recall curve — handles class imbalance |

## 6. The Mining Pipeline (Decoder)

### Overview

The decoder takes a trained model and a target graph dataset, then discovers frequent subgraph patterns automatically.

### Step-by-Step Flow

```
Input: Trained model + target graphs
    │
    ├── 1. Load model checkpoint
    ├── 2. Sample neighborhoods from target graphs
    │      (BFS from seed nodes or random walk)
    ├── 3. Generate embeddings for all neighborhoods
    │      (via trained GNN encoder)
    ├── 4. Release target graphs from memory
    ├── 5. Run search agent to discover patterns:
    │      For each trial:
    │         a. Pick a random seed neighborhood
    │         b. Grow pattern one node at a time
    │         c. Score each candidate using order embedding
    │         d. Keep the best-scoring candidate
    │         e. Repeat until pattern reaches max size
    │      Aggregate all discovered patterns across trials
    ├── 6. Global Frequency Validation:
    │      For each discovered pattern:
    │         Embed pattern → compare against all neighborhood embeddings
    │         Count how many neighborhoods contain this pattern
    ├── 7. Rank patterns by frequency
    ├── 8. Deduplicate using WL hashing
    ├── 9. Save results (PKL, JSON)
    └── 10. Generate interactive HTML visualizations
```

### Search Strategies

**Greedy Search**:

Start from a random seed node. At each step, consider all neighboring nodes as candidates. Score each candidate (current pattern + one more node) using the order embedding model. Pick the candidate with the lowest margin violation score (i.e., the one that best "fits" as a subgraph of the seed neighborhood). Repeat until the pattern reaches maximum size.

```
Algorithm: Greedy Pattern Growth
  pattern = {seed_node}
  frontier = neighbors(seed_node)
  
  while |pattern| < max_size and frontier is not empty:
      best_score = ∞
      best_node = None
      
      for each candidate in frontier:
          candidate_pattern = pattern ∪ {candidate}
          score = order_embedding_margin(candidate_pattern, seed_neighborhood)
          if score < best_score:
              best_score = score
              best_node = candidate
      
      pattern = pattern ∪ {best_node}
      frontier = (frontier - {best_node}) ∪ neighbors(best_node)
  
  return pattern
```

**Monte Carlo Tree Search (MCTS)**:

Balances exploration and exploitation using UCT (Upper Confidence Bound applied to Trees):

```
UCT(s, a) = Q(s, a) + c · √(ln(N(s)) / N(s, a))
```

- Q(s,a): Average score of taking action a in state s
- N(s): Number of times state s was visited
- N(s,a): Number of times action a was taken from state s
- c: Exploration constant

MCTS builds a search tree where:
1. **Selection**: Walk down the tree using UCT to pick the most promising path
2. **Expansion**: Add a new child node (pattern + new node)
3. **Rollout**: Score the new pattern using order embeddings
4. **Backpropagation**: Update Q values up the tree

**Beam Search**:

Maintains a set of top-K candidate patterns (beam). At each step, every candidate is expanded by one node, and the K best among all expansions are kept.

```
Algorithm: Beam Search
  beam = [{seed_node}]   — Start with K copies of the seed
  
  for step = 1 to max_size:
      candidates = []
      for each pattern in beam:
          for each neighbor in frontier(pattern):
              new_pattern = pattern ∪ {neighbor}
              score = evaluate(new_pattern)
              candidates.append((score, new_pattern))
      
      beam = top-K(candidates)   — Keep the K best
```

### Pattern Deduplication

Discovered patterns are deduplicated using **Weisfeiler-Lehman (WL) Graph Hashing**:

1. Assign initial labels to nodes (based on type, text, anchor status)
2. Iteratively update labels by hashing each node's label with its neighbors' labels
3. After K iterations, sort and concatenate all node labels
4. Two graphs with the same final hash are considered isomorphic

This is more efficient than pairwise isomorphism checks and handles both structural and semantic isomorphism.

### Global Frequency Validation

After discovering patterns, each pattern is re-checked against ALL neighborhood embeddings to compute its global support count:

```
For each pattern P:
    emb_P = model.embed(P)
    for each neighborhood N:
        score = order_embedding_margin(emb_P, emb_N)
        if score < threshold:
            increment support_count(P)
    
    frequency = support_count(P) / total_neighborhoods
```

Patterns with low frequency can be filtered out.

## 7. Semantic Label System

### Purpose

Real-world graphs have node and edge labels (e.g., "protein", "gene", "regulates", "interacts"). This project can incorporate these labels into the graph representation.

### UniversalLabelEncoder

```
Label text ──→ safe_label_text()
                  │
    ┌─────────────┼─────────────┐
    │             │             │
    ▼             ▼             ▼
Special      Disk Cache     Backend Dispatch
Tokens      (.npy files)        │
    │             │         ┌───┴───┐
    │             │         │       │
    ▼             ▼         ▼       ▼
Stable      Load cached  MiniLM  Hashing
Random      embedding   (384-dim) Vectorizer
Unit Vec                          (384-dim)
```

**Backends**:
1. **sentence-transformers (MiniLM)**: Uses `sentence-transformers/all-MiniLM-L6-v2` — a lightweight 384-dimensional text embedding model
2. **HashingVectorizer**: Falls back to character n-gram hashing (char_wb, ngrams 3-5, 384-dim) when sentence-transformers is unavailable
3. **Cache-only**: Reads pre-computed embeddings from `.npy` cache files

**Special tokens**:
- `__STRUCTURAL__`: For nodes without labels (e.g., structural-only patterns) — assigned a deterministic pseudo-random unit vector
- `__UNKNOWN__`: For unrecognized labels — also assigned a deterministic pseudo-random unit vector

**Deterministic caching**: Each label's embedding is cached to disk as a `.npy` file with a Blake2b hash of the label text as the filename. This ensures reproducibility.

## 8. Evaluation & Metrics

### For Subgraph Matching

The model is evaluated on a held-out validation set of graph pairs. The confusion matrix:

| | Predicted Subgraph | Predicted Not Subgraph |
|---|---|---|
| **Actually Subgraph** | TP (True Positive) | FN (False Negative) |
| **Actually Not** | FP (False Positive) | TN (True Negative) |

**Key metrics** (all reported at validation time):

- **Accuracy**: (TP + TN) / (TP + TN + FP + FN)
- **Precision**: TP / (TP + FP) — how trustworthy is a positive prediction
- **Recall**: TP / (TP + FN) — how many true subgraphs were found
- **AUROC**: Area under ROC curve — measures ranking quality independent of threshold
- **Average Precision**: Area under precision-recall curve — better for imbalanced data

### For Subgraph Mining

Mined patterns are evaluated by:

- **Frequency / Support**: How many times each pattern appears in the dataset
- **Pattern count per size**: How many unique patterns of each size (3, 4, 5 nodes) were discovered
- **Duplication rate**: How many discovered instances were duplicates (after WL hashing)
- **Pattern diversity**: Distribution of pattern types at each size

## 9. System Architecture

```
┌──────────────────────────────────────────────────────────┐
│                     app/ (FastAPI)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  API Routes   │  │ Mining Svc   │  │  LLM Service  │  │
│  │  POST /mine   │  │ (subprocess) │  │  (Gemini)     │  │
│  └──────────────┘  └──────┬───────┘  └──────────────┘  │
└─────────────────────────────┼────────────────────────────┘
                              │
┌─────────────────────────────┼────────────────────────────┐
│              subgraph_mining/ (SPMiner)                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────┐  │
│  │ decoder  │  │embedding │  │ search/               │  │
│  │ .py      │  │ .py      │  │ greedy │ mcts │ beam  │  │
│  └────┬─────┘  └────┬─────┘  └──────────────────────┘  │
└───────┼──────────────┼──────────────────────────────────┘
        │              │
┌───────┼──────────────┼──────────────────────────────────┐
│       │     common/  (Shared Infrastructure)            │
│  ┌────┴────┐  ┌──────┴─────┐  ┌──────────────────────┐  │
│  │ models  │  │   data      │  │   utils/features     │  │
│  │ .py     │  │   .py       │  │   /label_encoder     │  │
│  └─────────┘  └────────────┘  └──────────────────────┘  │
│                                                          │
│  ┌────────────┐  ┌────────────────┐  ┌───────────────┐  │
│  │combined_syn│  │feature_preproc │  │ label_vocab   │  │
│  │ .py        │  │ .py            │  │ .py           │  │
│  └────────────┘  └────────────────┘  └───────────────┘  │
└──────────────────────────────────────────────────────────┘
        │
┌───────┼──────────────────────────────────────────────────┐
│       │       subgraph_matching/ (NeuroMatch)             │
│  ┌────┴────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ train   │  │ test     │  │alignment │  │ config   │  │
│  │ .py     │  │ .py      │  │ .py      │  │ .py      │  │
│  └─────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────┐  │
│  │ tune.py  │  │ tuning/  │  │ hyp_search.py        │  │
│  │          │  │ bayesian │  │ (legacy grid)        │  │
│  │          │  │ │ grid   │  │                      │  │
│  └──────────┘  └──────────┘  └──────────────────────┘  │
└──────────────────────────────────────────────────────────┘
        │
┌───────┼──────────────────────────────────────────────────┐
│       │  visualizer/ (HTML Visualization)                │
│  ┌────┴────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │visualiz│  │extractor  │  │template  │  │ index_   │  │
│  │er.py   │  │ .py       │  │proc.py   │  │ gen.py   │  │
│  └─────────┘  └──────────┘  └──────────┘  └──────────┘  │
└──────────────────────────────────────────────────────────┘
```

## 10. Technology Stack

| Technology | Role | Why |
|---|---|---|
| **Python 3.10** | Language | Ecosystem for ML, graphs, data science |
| **PyTorch 2.x** | Deep learning | Automatic differentiation, GPU acceleration, neural network modules |
| **PyTorch Geometric** | GNN framework | Message passing, graph datasets, scatter operations |
| **DeepSnap** | Graph bridge | Connects NetworkX (graph manipulation) to PyTorch Geometric (neural computation) |
| **NetworkX** | Graph algorithms | Isomorphism, shortest paths, centrality, subgraph operations, layout |
| **NumPy** | Numerical computing | Array operations, statistics, random sampling |
| **SciPy** | Math & statistics | Statistical distributions, sparse matrices |
| **scikit-learn** | ML utilities | HashingVectorizer, TSNE, clustering, metrics |
| **sentence-transformers** | Text embeddings | MiniLM model for semantic label encoding |
| **Optuna** | Hyperparameter optimization | TPE-based Bayesian tuning |
| **FastAPI** | Web API | RESTful service for graph mining |
| **Docker** | Containerization | Reproducible builds, CI/CD |
| **GitHub Actions** | CI | Automated testing and validation |

## 11. Hyperparameter Tuning

The project supports two tuning strategies:

### Bayesian Tuning (Optuna)

Uses Tree-structured Parzen Estimator (TPE) to propose hyperparameter candidates. The search space:

| Hyperparameter | Range | Type |
|---|---|---|
| Learning rate | [1e-5, 3e-3] | Log-uniform |
| Weight decay | [0, 1e-3] | Uniform |
| Hidden dimension | [32, 64, 128, 256] | Categorical |
| Number of conv layers | [4, 8, 12] | Categorical |
| Dropout | [0, 0.5] | Uniform |
| Optimizer | adam, sgd, rmsprop, adagrad | Categorical |

TPE builds two probability density models from historical trials:
- ℓ(x): density of trials that performed well
- g(x): density of trials that performed poorly

New candidates are sampled where ℓ(x) / g(x) is maximized.

### Grid Search (TestTube)

Exhaustive Cartesian product of:
- conv_type: [GIN, SAGE]
- skip: [all, last]
- n_layers: [4, 8, 12]

Grid search tests ALL combinations, which is deterministic but exponential in the number of hyperparameters.

## 12. Containerization & CI

### Docker Images

- **Main Dockerfile (`Dockerfile`)**: Python 3.10, PyTorch 2.0.1 CPU, PyTorch Geometric, DeepSnap, everything needed for training and mining
- **Semantic Dockerfile (`Dockerfile.semantic`)**: Minimal image with sentence-transformers for label cache precomputation
- **CI Workflow (`.github/workflows/run.yml`)**: Builds Docker image, runs label cache precomputation, runs decoder for comprehensive testing

## 13. Summary

This project tackles the computationally hard problem of subgraph matching and mining through neural network embeddings. Instead of enumerating subgraphs combinatorially, it learns a continuous representation space where the subgraph relationship is preserved. This enables:

1. **Fast subgraph matching**: O(d) score computation per pair
2. **Generalization**: Trained models work on unseen graphs
3. **Noise tolerance**: Embedding-based approach handles structural variations
4. **Automatic pattern discovery**: Mining pipeline discovers frequent patterns without prior knowledge
5. **Semantic awareness**: Node and edge labels enrich graph representations
6. **Scalable mining**: Multiprocessing and memory-efficient variants handle large graphs
