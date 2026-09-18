# My Contributions — AlexKalll

**GitHub**: AlexKalll  
**Repository**: `rejuve-bio/neural-subgraph-matcher-miner`  
**Role**: Individual contributor (not maintainer) — I submitted pull requests that were reviewed and merged by project maintainers.

---

## Pull Request #23 — Reduce Docker Build Context / Storage Size

**Branch**: `docker-build-cleanups`  
**Status**: ✅ Merged into `main`  
**Merged by**: kedistS (maintainer)  
**Date**: Feb 10, 2026  
**Commits**: 3  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/23

---

### For Non-Technical Audience

**What problem did this solve?**

Imagine you're packing a suitcase to mail to someone. If you throw in your entire closet (including old clothes, trash, empty boxes), the suitcase becomes huge, heavy, and expensive to ship. The Docker image build was doing exactly this — including unnecessary gigabytes of temporary files, making the build slow and unreliable.

Additionally, if the person receiving the suitcase has a slow internet connection, they might give up waiting before it arrives. The Docker build had a short timeout that would fail on slow networks.

**What did I change?**

1. **Added a "packing list"** (`.dockerignore`): Told Docker which files to skip when building the image, just like telling the post office "ignore this pile of trash before packing."
2. **Extended the waiting time**: Increased the download timeout so slow internet connections don't cause the build to fail.
3. **Removed duplicate code**: Found two copies of the same function in the codebase and removed one, so there's only one source of truth.

**Why does this matter?**

- Docker builds went from transferring ~4GB of unnecessary data to ~215MB
- Builds are faster and more reliable
- Cleaner code with no duplication

---

### For Technical Audience

**Motivation**

The project's Docker build was degrading developer experience:
1. **Massive build context**: The `docker build` command sends the entire project directory to the Docker daemon as "build context." Without `.dockerignore`, this included `venv/` (~1GB), `.git/` (hundreds of MB), `__pycache__/`, datasets, results, and plots — observed at ~4GB total.
2. **Download timeouts**: PyTorch and PyTorch Geometric wheels are several hundred MB each. The default pip timeout of 15 seconds was insufficient for slow networks.
3. **Code duplication**: `get_device()` (returns `torch.device("cuda" if torch.cuda.is_available() else "cpu")`) existed in two modules — once in `common/utils.py` and again in `subgraph_mining/decoder.py`. This could cause subtle bugs if one version diverged.

**Changes**

| File | Change | Technical Detail |
|---|---|---|
| `.dockerignore` | **New file** | Excluded `.git/`, `venv/`, `__pycache__/`, `.pytest_cache/`, `.python-version`, `ckpt/model.pt`, `plots/`, `results/`, `runs/`, `analyze/`, `data/`, `artifacts/`, `scripts/` |
| `Dockerfile` | **Added env vars** | `ENV PIP_DEFAULT_TIMEOUT=300` (was implicit 15s), `ENV PIP_NO_BUILD_ISOLATION=1` |
| `common/utils.py` | **Kept canonical `get_device()`** | Removed the duplicate from `subgraph_mining/decoder.py` |

**Impact**

| Metric | Before | After |
|---|---|---|
| Docker build context size | ~4 GB | ~215 MB |
| Build time (slow network) | Frequent timeout failures | Reliable completion |
| Code duplication | `get_device()` in 2 files | 1 source of truth |

---

## Pull Request #30 — Modularize decoder.py and Experiment with Search Outputs

**Branch**: `refactor-miner`  
**Status**: ✅ Merged into `main`  
**Merged by**: kedistS (maintainer)  
**Date**: Apr 22, 2026  
**Commits**: 25  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/30

---

### For Non-Technical Audience

**What problem did this solve?**

The main mining program (`decoder.py`) had grown into a massive single file — like a Swiss Army knife that had become too big to hold. Everything was tangled together: graph embedding generation, search strategies, visualization, and the main control flow were all in one file with thousands of lines. This made it:
- **Hard to understand**: You had to read the entire file to find one specific function
- **Hard to debug**: A bug in embedding generation could break visualization code
- **Hard to extend**: Adding a new search strategy meant modifying the giant file
- **Nearly impossible to test**: You couldn't test embedding generation without running the entire pipeline

Additionally, some of the search methods (Beam, MCTS) weren't saving their results properly — like a chef who cooks meals but forgets to plate them before serving.

**What did I change?**

1. **Split the giant file into focused modules**:
   - Created `embedding.py` — handles all graph-to-vector conversion
   - Created `search/` directory — each search strategy (Greedy, MCTS, Beam) gets its own file
   - Created a proper `visualizer.py` — handles all visualization logic
   - Left `decoder.py` as a lean orchestrator that ties everything together

2. **Fixed search agents**: Made MCTS and Beam search save their discovered patterns so the system could visualize them.

3. **Improved graph type handling**: Fixed bugs where directed graphs were sometimes treated as undirected.

4. **Added graceful fallback for dataset downloads**: If the default TU dataset URL fails (404 error), the system can use a configured alternative.

5. **Optimized greedy search**: Added batched embedding computation and memory-efficient variants to handle larger graphs.

6. **Integrated the semantic label system**: Made the mining pipeline work with the new semantic (text-label) feature system that another teammate had built.

**Why does this matter?**

- The codebase is now modular and maintainable — each component can be understood, tested, and extended independently
- MCTS and Beam search now produce complete results with visualizations
- The pipeline works correctly for both directed and undirected graphs
- Larger graphs can be mined efficiently with the memory-efficient search variants

---

### For Technical Audience

**Motivation**

The original `decoder.py` had grown to ~1100 lines containing:
- Dataset loading and configuration (~200 lines)
- Graph embedding generation with DataLoader, streaming, and fallback logic (~200 lines)
- Greedy, MCTS, and Beam search agent classes (~400 lines)
- Visualization and result saving (~150 lines)
- Entry point and CLI parsing (~150 lines)

This violated the Single Responsibility Principle and made parallel development difficult. The team had recently added semantic label features and a new visualizer module, and `decoder.py` needed to be updated to work with these.

**Architectural Refactoring**

**Before** (monolithic):
```
decoder.py (~1100 lines)
  ├── Dataset loading & config
  ├── Embedding generation (TargetedDataset, StreamingNeighborhoodDataset, collate_fn)
  ├── GreedySearchAgent, MCTSSearchAgent, BeamSearchAgent classes
  ├── Visualization logic (save_and_visualize_all_instances)
  ├── result saving (PKL, JSON)
  └── main() entry point
```

**After** (modular):
```
decoder.py (~350 lines)           — Orchestrator: loads model, calls sub-modules
embedding.py (~210 lines)         — Embedding generation: TargetedDataset, StreamingNeighborhoodDataset,
                                    LazyNeighborhoodGraphList, collate_fn, generate_target_embeddings
search/
  ├── base.py (~35 lines)         — Abstract SearchAgent base class
  ├── greedy.py (~397 lines)      — GreedySearchAgent, MemoryEfficientGreedyAgent
  ├── mcts.py (~312 lines)        — MCTSSearchAgent, MemoryEfficientMCTSAgent
  ├── beam.py (~240 lines)        — BeamSearchAgent
  └── __init__.py (~13 lines)     — Package exports
visualizer/
  └── visualizer.py (~348 lines)  — save_and_visualize_all_instances, GraphDataExtractor,
                                    HTMLTemplateProcessor, IndexHTMLGenerator
```

**Detailed Changes by Category**

#### 1. Modular Extraction

- **`embedding.py` (new)**: Extracted `TargetedDataset`, `StreamingNeighborhoodDataset`, `LazyNeighborhoodGraphList`, `collate_fn()`, `generate_target_embeddings()` from `decoder.py`. These handle all graph-to-embedding conversion with:
  - BFS-based neighborhood extraction with radius constraint
  - Node anchoring (marking seed node as anchor=1)
  - Standardized graph conversion via `utils.standardize_graph()`
  - Batched embedding generation with `DataLoader`
  - Automatic SHM-limit fallback to single-process mode
  - Lazy evaluation for memory efficiency

- **`search/` package (new)**: Extracted all three search agents into separate files with a shared base class:
  - `search/base.py`: `SearchAgent` abstract class with `init_search()` → `step()` → `finish_search()` lifecycle
  - `search/greedy.py`: `GreedySearchAgent` — greedy pattern growth with multiprocessing
  - `search/mcts.py`: `MCTSSearchAgent` — Monte Carlo Tree Search with UCT scores
  - `search/beam.py`: `BeamSearchAgent` — beam search with top-K candidate maintenance

- **Visualization extracted to `visualizer/visualizer.py`**: The `save_and_visualize_all_instances()` function was already duplicated between the old `visualizer.py` and `decoder.py`. Unified to live in `visualizer.py` only.

#### 2. Critical Bug Fixes

- **MCTS and Beam search not saving counts**: Both agents were missing `self.counts` and `self.cand_patterns` initialization. Search would discover patterns but `finish_search()` would find nothing to rank — resulting in zero visualizations. Fix: Added `self.counts = defaultdict(lambda: defaultdict(list))` and proper pattern collection in both agents.

- **TU dataset URL fallback**: The TU dataset download URL was hardcoded. If the URL returned 404 (which happened with some dataset versions), the entire pipeline crashed. Fix: Added environment variable `TU_DATASET_URL` with fallback to the default, and graceful error handling.

- **Graph type handling**: `embedding.py` `extract_neighborhood()` now checks `args.graph_type` to use `successors()|predecessors()` for directed graphs vs `neighbors()` for undirected — fixing crashes when mining directed graphs.

#### 3. Greedy Search Optimization

- **`utils.batch_nx_graphs()` (new)**: Added a lightweight function that converts a list of NetworkX graphs to a single DeepSnap `Batch` in one call — reducing per-graph overhead.
- **Batched candidate scoring**: `run_greedy_trial()` now scores all candidate expansions at once via `batch_nx_graphs()` instead of one-by-one
- **MemoryEfficientGreedyAgent**: Added FP16 support and streaming neighborhood generation for graphs too large to fit in GPU memory

#### 4. Semantic Label System Integration

- **`_configure_worker_runtime()`**: Added initialization of the semantic label encoder and feature augmenter inside worker processes. Mining now works with `semantic_mode=hybrid_text`, loading MiniLM embeddings for node/edge labels.
- **`configure_semantic_hash()`**: Called from workers to make WL hashing semantic-aware (incorporates label text buckets alongside structural information)

#### 5. Model Metadata System

- **`apply_model_metadata_to_args()`** (in `utils.py`): When loading a pre-trained checkpoint, the decoder reads a `.meta.json` file alongside the `.pt` file. This metadata includes the training configuration (semantic mode, label encoder backend, cache directory, etc.) and is applied to runtime args — ensuring the mining pipeline uses exactly the same configuration the model was trained with.

#### 6. Additional Files Added

| File | Purpose |
|---|---|
| `common/label_encoder.py` (new) | `UniversalLabelEncoder` — frozen MiniLM text encoder with HashingVectorizer fallback and disk cache |
| `common/label_vocab.py` (new) | Vocabulary management for node/edge labels — deterministic integer ID assignment |
| `common/models.py` (extended) | Added `AttributeEncoder`, `EdgeAttributeEncoder`, relation-aware GNN variants (R-GCN) |
| `scripts/precompute_label_cache.py` (new) | Pre-computes MiniLM embeddings for label caches, enabling `cache_only` mode at runtime |
| `requirements-semantic.txt` (new) | Minimal dependency file for sentence-transformers-only Docker image |
| `README.md` (updated) | Documentation for new features and usage |

**Files Changed**: 34 files, +3,831 lines, −2,040 lines

---

### Impact / Results

| Area | Before | After |
|---|---|---|
| `decoder.py` length | ~1100 lines | ~350 lines |
| Search agent bugs | MCTS/Beam produced empty visualizations | All three strategies produce patterns + visualizations |
| Graph type handling | Directed graphs sometimes processed as undirected | Correct `successors`/`predecessors` vs `neighbors` dispatch |
| GPU memory (large graphs) | OOM errors | FP16 + streaming neighborhoods handle larger graphs |
| Semantic labels | Not supported in mining pipeline | Full `hybrid_text` mode with MiniLM embeddings |
| Model-checkpoint compatibility | Runtime config mismatch | `.meta.json` restores exact training config |
| CI | Not tested | `run.yml` builds Docker, runs `precompute_label_cache.py` + `decoder.py` |

## Pull Request #27 — Hyperparameter Tuning: Grid Search & Bayesian Optimization

**Branch**: `hyp-tuning`  
**Status**: 🔴 Open (unmerged) — [AlexKalll/neural-subgraph-matcher-miner](https://github.com/AlexKalll/neural-subgraph-matcher-miner/tree/hyp-tuning)  
**Commits**: 17  
**PR Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/27

---

### For Non-Technical Audience

**What problem did this solve?**

Training the neural network requires choosing many "knobs" — learning rate, network size, dropout rate, optimizer type — called hyperparameters. Before this PR, adjusting these knobs was a manual, all-or-nothing process:

- If you wanted to train a model, hyperparameter search was forced in the same script, with no separate path for just training a single configuration.
- Grid search required the `test_tube` library, and there was no Bayesian optimization at all.
- There was no way to say "track the model checkpoint that gets the best validation score, not just the last one" — so you could accidentally keep a bad checkpoint.

This PR solves these problems by:
1. Creating a dedicated tuning entrypoint
2. Adding Bayesian optimization with Optuna (smarter search than grid)
3. Making training a separate, clean "train only" mode
4. Adding best-checkpoint-by-metric tracking

**What did I change?**

1. **New tuning entrypoint** (`tune.py`): A dedicated command-line tool you run separately from training. It supports two strategies:
   - **Bayesian** (default): Uses Optuna's TPE algorithm — it tries promising hyperparameters more often, learning from past trials. This is like a chef tasting a dish and adjusting the recipe for the next batch, rather than blindly trying every possible combination.
   - **Grid**: Exhaustively tries all combinations of a predefined set of hyperparameter values (the old approach, wrapped cleanly).

2. **Modular tuner architecture (`tuning/` package)**:
   - `base.py` — Abstract interface that all tuners follow
   - `bayesian.py` — Optuna-based tuner that tunes learning rate, weight decay, hidden dimensions, layer count, dropout, and optimizer
   - `grid.py` — TestTube-based grid search wrapper

3. **Training is now just training**: `train.py` was cleaned of tuning logic. If you just want to train a model with known good parameters, you run `train.py` simply.

4. **Best-checkpoint-by-metric**: `test.py` now supports saving only the model checkpoint that achieves the best validation metric (average precision or AUROC), not just the last one.

**Why does this matter?**

- Hyperparameter search is now separate from training — you can tune first, then train with the best config
- Bayesian optimization finds better hyperparameters in fewer trials (25 trials instead of 256+ for exhaustive grid)
- You can compare tuning runs side-by-side (JSON results files)
- Training always keeps the best checkpoint, not the last one

---

### For Technical Audience

**Motivation**

The original codebase had tuning logic embedded directly inside `subgraph_matching/train.py` via a `--hyp_search` flag that used `test_tube.HyperOptArgumentParser`. This had several problems:

1. **No separation of concerns**: Every training run parsed grid-search arguments even when not tuning, and the training loop checked `hyp_search` branches on every batch.
2. **TestTube-only**: Only grid search was available, and it required a specific argument parser that was incompatible with the standard argparse used elsewhere.
3. **No best-checkpoint tracking**: `validation()` always overwrote `model_path` on every evaluation, keeping only the last checkpoint regardless of performance.
4. **Not reproducible**: Grid search trials produced no structured log of which hyperparameters were tried and what metrics they achieved.

**Architecture Change**

**Before** (monolithic):
```
subgraph_matching/train.py (~300 lines)
  ├── parse_encoder() — mixed argparse + test_tube
  ├── hyp_search logic (grid-only, forced in same CLI)
  ├── train_loop() with hyp_search branches
  └── no best-checkpoint tracking
```

**After** (modular):
```
subgraph_matching/
  ├── train.py                — Clean train-only (removed hyp_search)
  ├── test.py                 — Added save_best / save_best_metric
  ├── tune.py                 — NEW tuning entrypoint (126 lines)
  └── tuning/
      ├── __init__.py         — Package init
      ├── base.py             — Abstract BaseTuner interface (33 lines)
      ├── bayesian.py         — OptunaBayesianTuner (219 lines)
      ├── grid.py             — GridTuner wrapper (180 lines)
      ├── objectives.py       — Objective metric extraction (29 lines)
      └── README.md           — Tuning usage documentation (55 lines)
```

**Detailed Changes**

#### 1. New Tuning Entrypoint (`subgraph_matching/tune.py`)

- **Dual parser architecture**: Uses `_peek_tuning_method()` to inspect `--tuning_method` before full argument parsing. For Bayesian, uses standard argparse (clean, type-safe). For Grid, uses `test_tube.HyperOptArgumentParser` (backward compatible).
- **Shared training path**: Both tuners delegate to `train_loop()` from `train.py`, ensuring tuning uses exactly the same training code — no divergence.
- **CLI example**:
  ```
  python -m subgraph_matching.tune --tuning_method bayesian \
      --tuning_n_trials 25 --tuning_metric avg_prec

  python -m subgraph_matching.tune --tuning_method grid \
      --tuning_n_trials 50 --dataset PROTEINS
  ```

#### 2. Modular Tuner Package (`subgraph_matching/tuning/`)

**`base.py` — Abstract BaseTuner Interface**
```python
class BaseTuner(abc.ABC):
    @abc.abstractmethod
    def suggest(self, trial: Any) -> Dict[str, Any]: ...
    @abc.abstractmethod
    def objective(self, trial: Any) -> float: ...
    @abc.abstractmethod
    def run(self) -> Any: ...
    @abc.abstractmethod
    def save_best_config(self) -> Optional[str]: ...
```
This interface is generic enough to support Bayesian optimization, grid/random search, Population Based Training, or even ASHA/Hyperband in the future.

**`bayesian.py` — OptunaBayesianTuner**
- Uses **TPE (Tree-structured Parzen Estimator)** sampler from Optuna — the industry-standard algorithm for hyperparameter optimization
- Tunes 6 hyperparameters:
  - `lr` (log-uniform: 1e-5 to 3e-3)
  - `weight_decay` (uniform: 0.0 to 1e-3)
  - `hidden_dim` (categorical: 32, 64, 128, 256)
  - `n_layers` (categorical: 4, 8, 12) — controls GNN depth
  - `dropout` (uniform: 0.0 to 0.5)
  - `opt` (categorical: adam, sgd, rmsprop, adagrad)
- Model type and embedding type are intentionally **not** tuned — they're structural choices, not hyperparameters
- Per-trial isolation: Each trial writes results to `tuning_runs/bayesian-<timestamp>/trial-<N>/` with its own model checkpoint and logs
- Results persisted as `trials.jsonl` (JSON Lines — every trial appended, safe for long runs) and `best_config.json`
- A `best_command.txt` is generated with a ready-to-run `train.py` command for the best config
- Seeding: Optional random seed with deterministic per-trial seeding (`seed + trial.number`)

**`grid.py` — GridTuner**
- Wraps the existing `test_tube` HyperOptArgumentParser
- Iterates over `base_args.trials(n_trials)` which generates all hyperparameter combinations
- Same per-trial isolation and best-by-metric tracking as Bayesian tuner
- `n_trials=None` means exhaustive grid search
- `_write_best_command()` extracts the best trial's config and writes a copy-paste training command

**`objectives.py` — Metric Extraction**
- `ObjectiveSpec` dataclass — defines which metric to optimize
- `extract_objective()` — extracts a scalar from a metrics dict (supports `avg_prec` and `auroc`)
- Structured for future multi-objective optimization (frontier-based Pareto optimization)

#### 3. Modified `subgraph_matching/train.py`

- **Removed `--hyp_search` flag**: The old grid-search branch inside `train.py` that used `test_tube` parsers is gone. It's now in `tune.py` (grid tuner).
- **Removed `parse_encoder()` dual-mode**: Cleaned up to always use standard argparse.
- **Removed `--save_results` dead code**.
- **Train loop stays identical** — just no longer branches on `hyp_search`.

#### 4. Modified `subgraph_matching/test.py`

- **`save_best` checkpointing** (opt-in): When `args.save_best=True` and `args.save_best_metric` is set, `validation()` tracks the best value of the chosen metric across epochs. Only when a new best is found does it save `model.state_dict()` to disk.
- **Metrics tracked**: `avg_prec`, `auroc`, `acc`, `prec`, `recall`, `tn/fp/fn/tp` — stored on `args._best_metrics` for tuner consumption.
- **Backward compatible**: Default behavior (overwrite on every eval) is preserved when `save_best=False` (the default).

#### 5. Additional Changes

| File | Change |
|---|---|
| `subgraph_mining/embedding.py` | Bug fix: handle `AttributeError` when query graph is larger than target in node anchoring |
| `subgraph_mining/search/greedy.py` | Bug fix: restore model device after greedy search to prevent GPU/CPU mismatch |
| `.gitignore` | Added `venv/`, `tuning_runs/`, `*.pt` artifact patterns |
| `requirements.txt` | Added `optuna`; added `sentence-transformers`, `scipy`; unpinned `networkx` for Docker compatibility |

**Files Changed**: 14 files, +740 lines, −58 lines

---

### Impact / Results

| Area | Before | After |
|---|---|---|
| Tuning method | Grid-only via test_tube, embedded in train.py | Grid + Bayesian (Optuna TPE), separate tune.py |
| Tuning separation | `train.py --hyp_search <n>` | `python -m subgraph_matching.tune --tuning_method bayesian` |
| Checkpoint saving | Always overwrites, keeps last only | `save_best` keeps best-by-metric checkpoint |
| Trial isolation | All trials write to same model path | Per-trial directories + JSONL trial log |
| Reproducibility | No seed control | Optional seed + deterministic per-trial seeds |
| Class of tuner (future) | Not extensible | `BaseTuner` interface supports any strategy |
| Bayesian search | Not available | TPE with 6 hyperparameters, 25 trials default |
| Result consumption | No structured output | `best_config.json` + `best_command.txt` per run |
| Bug fixes | N/A | Embedding attr error fix, greedy device restore |

---

## Pull Request #33 — Fix post_mp Dimension Mismatch and Use CrossEntropyLoss

**Branch**: `fix/postmp-dim-crossent`  
**Status**: 🔴 Open (unmerged)  
**Date**: Mar 4, 2026  
**Commits**: 27 (3 fix commits on top of refactoring from PR #30)  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/33

---

### For Non-Technical Audience

**What problem did this solve?**

Neural networks are built from layers stacked on each other, like Lego bricks. Each layer takes an input of a certain size and produces an output of a certain size. For the network to work, consecutive layers must have matching sizes — the output of one must fit the input of the next.

The `post_mp` (post-message-passing) section of the network had a **mismatch bug**: one layer expected 128 numbers as input, but the previous layer was producing 64. This would cause the network to crash at runtime.

Additionally, the training loss function (NLLLoss) required the model's output to be pre-processed through a `LogSoftmax` layer, which is fragile. Switching to `CrossEntropyLoss` combines both steps internally — it's the modern, recommended approach.

Finally, when mining with a pre-trained checkpoint, the decoder would build a model using whatever CLI dimensions were provided — which might not match the checkpoint. This would cause silent errors or crashes.

**What did I change?**

1. **Fixed the post_mp dimension bug**: Changed one line so the layer sizes line up correctly.
2. **Replaced NLLLoss with CrossEntropyLoss**: Removed the fragile `LogSoftmax` layer.
3. **Synced decoder architecture to checkpoint**: The decoder now reads `hidden_dim` and `n_layers` directly from the saved model weights, ensuring perfect compatibility regardless of CLI arguments.

**Why does this matter?**

- Models no longer crash with dimension mismatch
- Training is numerically more stable
- The mining pipeline correctly loads any checkpoint

---

### For Technical Audience

**Motivation**

Three independent bugs:

1. **Dimension mismatch in `SkipLastGNN.post_mp`**: The third Linear layer used `nn.Linear(hidden_dim, 256)` when it should use `nn.Linear(output_opencode `hidden_dim != output_dim`.

2. **LogSoftmax + NLLLoss anti-pattern**: The classifier used `nn.Sequential(nn.Linear(1, 2), nn.LogSoftmax(dim=-1))` with `nn.NLLLoss()`. `CrossEntropyLoss` has better numerical stability via the log-sum-exp trick.

3. **Decoder checkpoint mismatch**: The decoder built models purely from CLI args then loaded arbitrary state dicts. If dimensions differed, `load_state_dict()` would crash or silently misalign weights.

**Changes**

#### 1. `common/models.py` — Dimension Fix + Classifier Cleanup

```diff
 # Third Linear in post_mp was wrong:
- nn.Linear(hidden_dim, 256), nn.ReLU(),
+ nn.Linear(output_dim, 256), nn.ReLU(),

 # Classifier removed LogSoftmax:
- self.clf_model = nn.Sequential(nn.Linear(1, 2), nn.LogSoftmax(dim=-1))
+ self.clf_model = nn.Sequential(nn.Linear(1, 2))
```

`output_dim` is the output of `nn.Linear(hidden_dim, output_dim)` — the immediately preceding layer. Previously the next layer expected `hidden_dim` inputs, which was off-by-one in the sequential chain.

#### 2. `subgraph_matching/train.py` — CrossEntropyLoss

```diff
- pred = model.clf_model(pred.unsqueeze(1))
- criterion = nn.NLLLoss()
- clf_loss = criterion(pred, labels)
+ logits = model.clf_model(pred.unsqueeze(1))
+ criterion = nn.CrossEntropyLoss()
+ clf_loss = criterion(logits, labels)
```

Raw logits (no softmax) → `CrossEntropyLoss` which applies softmax internally with the log-sum-exp trick for numerical stability.

#### 3. `subgraph_mining/decoder.py` — Checkpoint Architecture Sync

```python
def load_state_dict_and_sync_arch(args):
    state_dict = torch.load(args.model_path, map_location=utils.get_device())
    w = state_dict.get("emb_model.pre_mp.0.weight")  # first conv layer
    s = state_dict.get("emb_model.learnable_skip")   # skip tensor
    if w is not None:
        args.hidden_dim = int(w.shape[0])    # infer from weights
    if s is not None and s.ndim == 2:
        args.n_layers = int(s.shape[0])      # infer from skip tensor
    return state_dict
```

Called before model construction in both `pattern_growth()` and `pattern_growth_streaming()`, overriding CLI args with checkpoint values.

**Files Changed**: 3 files, +15 lines, −6 lines (unique fix changes)

---

### Impact / Results

| Area | Before | After |
|---|---|---|
| `post_mp` dimension | `Linear(hidden_dim, 256)` — crashed when `hidden_dim != output_dim` | `Linear(output_dim, 256)` — always correct |
| Loss function | `LogSoftmax + NLLLoss` (fragile) | `CrossEntropyLoss` (stable, standard) |
| Decoder checkpoint loading | CLI-driven — dimension mismatch risk | Reads `hidden_dim`/`n_layers` from weights |
| Mining inference | Silent failure with mismatched checkpoint | Always matches training architecture |

---

## Pull Request #46 — Search Strategy/Agents Performance Benchmarking Experimentation

**Branch**: `search-agents-benchmarking`  
**Status**: 🔴 Open (unmerged)  
**Date**: Mar 19, 2026  
**Commits**: 37  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/46

---

### For Non-Technical Audience

**What problem did this solve?**

The project has three search strategies (Greedy, MCTS, Beam) for mining subgraph patterns, but no one had ever measured which one was actually best. Questions like "which strategy finds the most patterns?", "which is fastest?", and "how do they scale with different settings?" were answered only by intuition, not data.

Additionally, there was a **bug in pattern frequency calculation**: the system was incorrectly counting how often each pattern appears. It was using the count after removing duplicates instead of the original discovery count — like saying "I found a coin once" when you actually found it 10 times but kept only one.

**What did I change?**

1. **Built an automated benchmarking system** (`experiment/search_strategies.py`): Runs all three search strategies across a grid of settings (3, 5, or 10 trials; 10, 20, 50, or 100 neighborhoods), measures results, and generates comparison plots automatically.

2. **Fixed the frequency calculation**: Split the metric into `frequency_score` (original raw count / trials) and `unique_frequency_score` (unique instances / trials), so both total discovery rate and unique pattern diversity are tracked.

3. **Tuned default search parameters**: Increased the default neighborhood radius from 3 to 8, and max pattern size from 3 to 10 — producing larger, more expressive patterns by default.

**Results (on ENZYMES dataset):**

| Strategy | Avg Patterns | Avg Runtime |
|---|---|---|
| **Greedy** | **35.3** | 162s |
| MCTS | 6.5 | **37s** (fastest) |
| Beam | 0.67 | 289s (slowest) |

- **Best config overall**: Greedy, 10 trials, 100 neighborhoods → 54 patterns in 178s
- **Key insight**: Greedy is most productive, MCTS is most time-efficient, Beam is the weakest

**Why does this matter?**

- First quantitative evidence of which search strategy works best
- The benchmarking script can be re-run on any dataset for reproducible comparisons
- Frequency metrics are now accurate, supporting downstream analysis
- Better defaults mean users get meaningful results out of the box

---

### For Technical Audience

**Motivation**

The project had three search agents with no systematic performance characterization. Questions about strategy selection, parameter sensitivity, and runtime scaling were unanswered. Additionally, `visualizer.py` had a subtle bug where `frequency_score` used the deduplicated instance count instead of the raw discovery count, skewing frequency analysis.

**Unique Changes**

This PR builds on the PR #30 refactoring (modular search agents) and PR #33 fixes (model architecture). Its unique contributions are:

#### 1. New Benchmarking Script (`experiment/search_strategies.py`) — 390 lines

**Grid Search Design**
- **Strategies**: `beam`, `greedy`, `mcts`
- **Trials grid**: `[3, 5, 10]` — number of independent search runs
- **Neighborhoods grid**: `[10, 20, 50, 100]` — number of seed neighborhoods to sample
- **Total configs**: 3 × 3 × 4 = 36 combinations

**Execution Architecture**
- Each config runs the decoder as a **subprocess** with a 400-second timeout
- **Crash-safe persistence**: Results appended to CSV after each individual run (not batched), so a crash at config 30 of 36 doesn't lose configs 1-29
- **Heuristic pruning** (`has_timeout_on_easier_config`): If a config with smaller neighborhoods or fewer trials timed out, harder configs with the same strategy are skipped and recorded as "pruned" — preventing the experiment from getting stuck
- **SKIP_ALREADY_DONE**: if the results CSV already contains a row for a config, it's skipped — supports resumption

**Metrics Collected Per Run**
- `n_patterns`: number of distinct subgraph patterns discovered
- `execution_time`: wall-clock runtime in seconds
- `strategy`, `dataset`, `n_trials`, `n_neighborhoods`
- Status: `completed`, `timeout`, or `pruned`

**Automated Analysis & Visualization**
- `plot_strategy_vs_runtime()` — grouped bar chart, error bars showing min/max across configs
- `plot_config_vs_patterns()` — scatter plot: neighborhoods vs patterns found, colored by strategy
- `build_strategy_summary()` — aggregates runs by strategy: mean patterns, mean runtime, run count
- `summarize_best()` — identifies best single config and best overall strategy
- Outputs: `results/<dataset>_experiment_results.csv`, `results/<dataset>_best_summary.txt`, plots

**Results Example (ENZYMES)**
```
Best config: greedy, n_trials=10, n_neighborhoods=100 → 54 patterns, 178.4s
Best algorithm (avg): greedy, avg_patterns=35.3, avg_runtime=162.3s
Strategy summary:
  beam   (runs=12): avg=0.67 patterns, 289s
  greedy (runs=12): avg=35.3 patterns, 162s
  mcts   (runs=12): avg=6.5 patterns,  37s
```

#### 2. Frequency Calculation Fix (`visualizer/visualizer.py`)

**Bug**: In `save_and_visualize_all_instances()` and `save_instances_to_json()`, the `frequency_score` was computed as `count / n_trials` where `count` was the deduplicated unique instance count — not the total raw discoveries.

**Fix**: Split into two clear metrics:

| Field | Meaning | Formula |
|---|---|---|
| `frequency_score` | Raw discovery rate | `original_count / n_trials` |
| `unique_frequency_score` | Unique pattern rate | `count / n_trials` |
| `discovery_frequency` | Per-instance discovery hits | `original_count` |

Added fields to JSON output: `original_count`, `unique_count`, `frequency_score`, `unique_frequency_score`, `discovery_frequency`, `duplication_rate`.

#### 3. Config Default Tuning (`subgraph_mining/config.py`)

| Parameter | Before | After | Reason |
|---|---|---|---|
| `radius` | 3 | **8** | Larger search radius captures more structural context |
| `min_neighborhood_size` | 2 | **3** | Skip trivial 2-node neighborhoods |
| `max_neighborhood_size` | 3 | **10** | Allow larger patterns to be discovered |
| `search_strategy` help | "greedy" or "mcts" | **"greedy" or "mcts" or "beam"** | Updated to reflect beam support |

**Files Changed**: 2 files unique to this PR (`experiment/search_strategies.py` + `visualizer/visualizer.py` + `subgraph_mining/config.py`), 390+ lines net new

---

### Impact / Results

| Area | Before | After |
|---|---|---|
| Benchmarking | None — no systematic comparison | Automated grid search across 36 configs with plots |
| Frequency metrics | `frequency_score` used deduplicated count | Separate `frequency_score` (raw) and `unique_frequency_score` |
| Default radius | 3 | 8 — larger pattern context |
| Default max pattern size | 3 | 10 — more expressive patterns |
| Strategy ranking | Unknown | Greedy > MCTS > Beam (on ENZYMES) |
| Experiment reproducibility | Manual, not repeatable | Script can be re-run on any dataset |
| Crash recovery | All results lost on crash | Per-run CSV appending, resume support |

---

## Pull Request #47 — Replace Custom GIN & SAGE Convs + Full R-GCN Support + Normalization Layers

**Branch**: `add-RGCN`  
**Status**: 🔴 Open (unmerged) — has merge conflicts from upstream `main` changes  
**Date**: May 1, 2026  
**Commits**: 7  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/47

---

### For Non-Technical Audience

**What problem did this solve?**

The graph neural network (GNN) model had three major issues:

1. **Custom convolution implementations**: The GIN (Graph Isomorphism Network) and SAGE (GraphSAGE) convolution layers were handwritten from scratch. This meant the project was maintaining its own versions of well-established algorithms — prone to bugs, missing optimizations from the official library, and hard to maintain.

2. **No R-GCN support**: The project needed relational graph convolution (R-GCN) for graphs with multiple edge types (e.g., chemical bonds, social network relationships). A teammate had built a custom R-GCN, but it was a separate encoder that didn't integrate with the main GNN pipeline — you had to choose one or the other.

3. **Weak post-processing layers**: After message-passing, the network's post-MLP (multi-layer perceptron) was shallow (5 layers) and lacked modern normalization techniques like LayerNorm and BatchNorm, making training less stable.

**What did I change?**

1. **Replaced custom GINConv with PyTorch Geometric's official `GINConv`**: Removed ~38 lines of custom code.
2. **Replaced custom SAGEConv with PyTorch Geometric's official `SAGEConv`**: Removed ~52 lines of custom code.
3. **Integrated R-GCN directly into `SkipLastGNN`**: Every GNN variant (GCN, GIN, SAGE, GAT, RGCN) now lives in one unified architecture with shared skip-connection logic. Added `--num_relations` and `--num_bases` CLI parameters.
4. **Enhanced `post_mp` with LayerNorm and wider intermediate dimensions**: Replaced the old 5-layer MLP with a deeper 7-layer design using `hidden_dim * 2` intermediate size and `LayerNorm` after every linear layer.
5. **Enabled BatchNorm**: Activated `nn.BatchNorm1d` on the final embedding (previously commented out).
6. **Removed the separate custom R-GCN encoder** (`RGCNBasisConv`, `RGCNBasisGNN`, `SAGEConv`, `GINConv`): ~190 lines of deleted custom code.

**Why does this matter?**

- Uses battle-tested, optimized PyTorch Geometric implementations — faster, fewer bugs, automatic updates
- R-GCN works with all existing features (skip connections, dropout, batch norm, the full decoder pipeline)
- The deeper post-MLP with LayerNorm + BatchNorm improves training convergence and stability
- ~190 fewer lines of custom code to maintain

---

### For Technical Audience

**Motivation**

The project's GNN architecture suffered from three independent but interlocking problems:

1. **Custom conv implementations were redundant maintenance burden**: `GINConv` (lines 396-424 in main) and `SAGEConv` (lines 345-393) were hand-written `MessagePassing` subclasses that duplicated functionality already available and better-maintained in `torch_geometric.nn`. The custom `GINConv` used a simple `add` aggregation with no edge-weight normalization, and the custom `SAGEConv` used a custom `lin` + `lin_update` pattern that was a simplified subset of the official `SAGEConv`. Both lacked the optimizations, edge-case handling, and test coverage of the PyG versions.

2. **R-GCN was siloed in a separate encoder**: The `RGCNBasisGNN` class (lines 266-343) was a completely separate encoder with its own `forward()` loop duplicating the skip-connection logic that already existed in `SkipLastGNN`. It used `RGCNBasisConv` (lines 236-263), a custom basis-decomposition MessagePassing that manually computed `torch.einsum('rb,bij->rij', coeff, bases)` and `torch.bmm` in `message`. This meant:
   - No shared code with the main encoder
   - No support for PNA aggregators (sum/mean/max)
   - Separate post_mp (still had the dimension bug from PR #33)
   - `_build_graph_encoder()` had an `if encoder_type == "rgcn_basis"` branch that bypassed `SkipLastGNN`

3. **Weak normalization**: `SkipLastGNN.post_mp` had no LayerNorm anywhere, and `BatchNorm1d` was commented out. This made deep networks (n_layers > 4) prone to activation explosion or vanishing gradients.

**Architecture Change — Unified SkipLastGNN**

**Before** (main):
```
_build_graph_encoder()
  ├── encoder_type == "rgcn_basis" → RGCNBasisGNN (separate, ~80 lines)
  │   ├── RGCNBasisConv (custom MessagePassing, ~30 lines)
  │   └── duplicate skip logic, duplicate post_mp
  └── encoder_type == "baseline" → SkipLastGNN (~120 lines)
      ├── build_conv_model():
      │   ├── "GIN" → GINConv (custom, ~28 lines)
      │   ├── "SAGE" → SAGEConv (custom, ~48 lines)
      │   └── "PNA" → SAGEConv (custom)
```

**After** (add-RGCN):
```
SkipLastGNN (~185 lines, unified)
  ├── batch_norm (newly enabled)
  ├── num_relations, num_bases (RGCN support)
  ├── build_conv_model():
  │   ├── "GIN" → pyg_nn.GINConv (official)
  │   ├── "SAGE" → pyg_nn.SAGEConv (official)
  │   ├── "PNA" → pyg_nn.SAGEConv (official)
  │   └── "RGCN" → pyg_nn.RGCNConv (official, new)
  └── forward():
      ├── edge_type extraction for RGCN
      ├── RGCN branch in all 3 skip modes
      └── batch_norm applied after post_mp
```

**Detailed Changes**

#### 1. Replace Custom Convolutions with PyTorch Geometric Official (`common/models.py`)

**Custom GINConv** (removed, −28 lines):
```python
# main: custom MessagePassing with manual edge_weight handling
class GINConv(pyg_nn.MessagePassing):
    def __init__(self, nn, eps=0, train_eps=False, **kwargs):
        ...
    def forward(self, x, edge_index, edge_weight=None):
        x = x.unsqueeze(-1) if x.dim() == 1 else x
        edge_index, edge_weight = pyg_utils.remove_self_loops(edge_index, edge_weight)
        out = self.nn((1 + self.eps) * x + self.propagate(edge_index, x=x, edge_weight=edge_weight))
        return out
```
**Replaced with** (add-RGCN, +1 line):
```python
# add-RGCN: use official pyg_nn.GINConv
return lambda i, h: pyg_nn.GINConv(nn.Sequential(
    nn.Linear(i, h), nn.ReLU(), nn.Linear(h, h)))
```
The `pyg_nn.GINConv` uses the same `(1+eps)*x + sum(neighbor_features)` formula internally but is better optimized, handles edge weights, and is actively maintained.

**Custom SAGEConv** (removed, −48 lines):
```python
# main: custom MessagePassing with lin + lin_update
class SAGEConv(pyg_nn.MessagePassing):
    def forward(self, x, edge_index, ...):
        edge_index, _ = pyg_utils.remove_self_loops(edge_index)
        return self.propagate(edge_index, ...)
    def message(self, x_j, edge_weight):
        return self.lin(x_j)
    def update(self, aggr_out, x, res_n_id):
        aggr_out = torch.cat([aggr_out, x], dim=-1)
        aggr_out = self.lin_update(aggr_out)
        return aggr_out
```
**Replaced with** (+1 line):
```python
# add-RGCN: use official pyg_nn.SAGEConv
return pyg_nn.SAGEConv
```
The official `SAGEConv` supports `aggr="mean"` (default), bias, normalization, and root-weight — all absent from the custom version.

#### 2. R-GCN Integration into SkipLastGNN (`common/models.py`)

**Before**: R-GCN was a completely separate encoder class `RGCNBasisGNN` with its own skip-connection loop and post-MLP. The `_build_graph_encoder()` function dispatched to it separately:
```python
def _build_graph_encoder(input_dim, hidden_dim, args):
    encoder_type = getattr(args, "encoder_type", "baseline")
    if encoder_type == "rgcn_basis":
        return RGCNBasisGNN(input_dim, hidden_dim, hidden_dim, args)
    return SkipLastGNN(input_dim, hidden_dim, hidden_dim, args)
```

**After**: R-GCN is a first-class convolution type in `SkipLastGNN`:
```python
class SkipLastGNN(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim, args):
        super().__init__()
        self.num_relations = args.num_relations  # NEW
        self.num_bases = args.num_bases          # NEW
        ...

    def build_conv_model(self, model_type, n_inner_layers):
        ...
        elif model_type == "RGCN":               # NEW case
            return lambda i, h: pyg_nn.RGCNConv(
                i, h, self.num_relations, self.num_bases)
```

**`pyg_nn.RGCNConv`** uses basis decomposition internally (`W_r = sum_{b=1..B} a_{rb} * V_b`) — same mathematical approach as the custom `RGCNBasisConv` but implemented in optimized C++/CUDA.

**Forward pass changes for RGCN**:
```python
def forward(self, data):
    ...
    # RGCN needs edge_type tensor
    edge_type = None
    if self.conv_type == "RGCN":
        if hasattr(data, "edge_type") and data.edge_type is not None:
            edge_type = data.edge_type
        else:
            # Fallback: all edges are relation type 0
            edge_type = torch.zeros(edge_index.size(1), 
                dtype=torch.long, device=edge_index.device)
    
    # RGCN convs take (x, edge_index, edge_type) instead of (x, edge_index)
    for i in range(len(self.convs)):
        if self.conv_type == "RGCN":
            x = self.convs[i](curr_emb, edge_index, edge_type)
        else:
            x = self.convs[i](curr_emb, edge_index)
```

Three RGCN branches were added — one for each skip mode (`learnable`, `all`, and default) — since `RGCNConv.forward()` requires the 3rd argument `edge_type` while other convs (GCN, GIN, SAGE, GAT) take only 2.

#### 3. Enhanced post_mp with LayerNorm (`common/models.py`)

**Before** (5 layers, no LayerNorm, dimension bug from PR #33 still present):
```python
self.post_mp = nn.Sequential(
    nn.Linear(post_input_dim, hidden_dim), nn.Dropout(args.dropout),
    nn.LeakyReLU(0.1),
    nn.Linear(hidden_dim, output_dim),
    nn.ReLU(),
    nn.Linear(hidden_dim, 256), nn.ReLU(),           # BUG: should be output_dim
    nn.Linear(256, hidden_dim))
```

**After** (7 layers, LayerNorm after each Linear, wider intermediate, no dimension bug because the output is `hidden_dim -> output_dim` in a single step):
```python
self.post_mp = nn.Sequential(
    nn.Linear(post_input_dim, hidden_dim * 2),       # Wider: hidden_dim * 2
    nn.Dropout(args.dropout),
    nn.LayerNorm(hidden_dim * 2),                    # NEW: LayerNorm
    nn.LeakyReLU(0.1),
    nn.Linear(hidden_dim * 2, hidden_dim),
    nn.Dropout(args.dropout),
    nn.LayerNorm(hidden_dim),                        # NEW: LayerNorm
    nn.LeakyReLU(0.1),
    nn.Linear(hidden_dim, output_dim))               # Clean: single step to output_dim
```

Key improvements:
- **Wider**: `hidden_dim * 2` intermediate gives the network more expressiveness
- **LayerNorm**: Normalizes across feature dimensions, stabilizing training independent of batch size (unlike BatchNorm). Critical for small-batch training scenarios
- **Clean dims**: No dimension-mismatch bug — goes cleanly from `post_input_dim → hidden_dim*2 → hidden_dim → output_dim`
- **Consistent activation**: All activations are `LeakyReLU(0.1)` instead of mixing `ReLU` and `LeakyReLU`

#### 4. BatchNorm Enabled (`common/models.py`)

**Before**:
```python
#self.batch_norm = nn.BatchNorm1d(output_dim, eps=1e-5, momentum=0.1)
...
emb = self.post_mp(emb)
#emb = self.batch_norm(emb)   # TODO: test
return emb
```

**After**:
```python
self.batch_norm = nn.BatchNorm1d(output_dim)  # Previously commented out
...
emb = self.post_mp(emb)
emb = self.batch_norm(emb)                     # NEW: enabled
out = F.log_softmax(emb, dim=1)                # NEW: log_softmax (though return emb is the actual output)
return emb
```

`BatchNorm1d` normalizes the final embedding across the batch dimension, reducing internal covariate shift. The `log_softmax` is computed for potential use by `loss()` even though the return value is the un-normalized embedding (the `OrderEmbedder.criterion` uses the raw embedding for the order-embedding loss, not the classification head).

#### 5. Removed Custom Encoder Classes (net −190 lines)

The following classes were removed entirely:

| Class | Lines | Purpose | Superseded By |
|---|---|---|---|
| `SAGEConv` | 48 | Custom SAGE message passing | `pyg_nn.SAGEConv` |
| `GINConv` | 28 | Custom GIN message passing | `pyg_nn.GINConv` |
| `RGCNBasisConv` | 28 | Custom RGCN basis-decomposition conv | `pyg_nn.RGCNConv` |
| `RGCNBasisGNN` | 78 | Full GNN using custom RGCNConv | `SkipLastGNN(conv_type='RGCN')` |

#### 6. Configuration Changes (`subgraph_matching/config.py`, `subgraph_matching/hyp_search.py`)

| File | Change |
|---|---|
| `config.py` | Added `--num_relations` (int, default 1): Number of edge relation types |
| `config.py` | Added `--num_bases` (int, default 1): Number of bases for RGCN basis decomposition |
| `hyp_search.py` | Added `'RGCN'` to tunable `conv_type` options: `['GIN', 'SAGE', 'RGCN']` |
| `hyp_search.py` | Added `--num_relations` and `--num_bases` as non-tunable args |

**Files Changed**: 4 files, +47 insertions, −210 deletions (+1 binary checkpoint replacement)

---

### Architectural Diagram (SkipLastGNN Forward Pass)

```
data ──┬──> pre_mp (Linear) ──> x
       │
       └──> RGCN? → extract edge_type from data.edge_type
       
for i in range(n_layers):
    ┌─────────────────────────────────────┐
    │ Skip Connection Logic                │
    │  learnable: all_emb * sigmoid(W[i])  │
    │  all:       concat(all prev layers)  │
    │  default:   just current x           │
    └─────────────────┬───────────────────┘
                      │
                      v
    ┌─────────────────────────────────────┐
    │ Conv Layer (per conv_type):          │
    │  GCN:   pyg_nn.GCNConv(x, edge_idx)  │
    │  GIN:   pyg_nn.GINConv(x, edge_idx)  │
    │  SAGE:  pyg_nn.SAGEConv(x, edge_idx) │
    │  GAT:   pyg_nn.GATConv(x, edge_idx)  │
    │  RGCN:  pyg_nn.RGCNConv(x, edge_idx, │
    │                       edge_type)     │
    │  PNA:   sum/mean/max aggregators     │
    └─────────────────┬───────────────────┘
                      │
                      v
               ReLU → Dropout
                      │
                      v
         emb = concat(emb, x)  ←── skip connection
       
emb = global_add_pool(emb, batch)  ←── graph-level readout

emb = post_mp(emb):
    Linear(hidden*(n_layers+1) → hidden*2)
    Dropout → LayerNorm → LeakyReLU
    Linear(hidden*2 → hidden)
    Dropout → LayerNorm → LeakyReLU
    Linear(hidden → output_dim)

emb = BatchNorm1d(emb)  ←── newly enabled
return emb
```

---

### Impact / Results

| Area | Before (main) | After (add-RGCN) |
|---|---|---|
| GIN implementation | Custom 28-line `MessagePassing` | Official `pyg_nn.GINConv` (optimized, tested) |
| SAGE implementation | Custom 48-line `MessagePassing` | Official `pyg_nn.SAGEConv` (optimized, tested) |
| R-GCN support | Separate `RGCNBasisGNN` encoder (78 lines) | Integrated into `SkipLastGNN` via `conv_type='RGCN'` |
| post_mp architecture | 5 layers, no LayerNorm, dimension bug | 7 layers, LayerNorm after each Linear, clean dimensions |
| Intermediate width | `hidden_dim` | `hidden_dim * 2` (more expressive) |
| BatchNorm | Commented out (`#self.batch_norm`) | Enabled: `self.batch_norm(emb)` after post_mp |
| Custom code deleted | 4 classes: SAGEConv, GINConv, RGCNBasisConv, RGCNBasisGNN | Replaced with 3 PyG calls: `pyg_nn.SAGEConv`, `GINConv`, `RGCNConv` |
| Conv type options | GIN, SAGE | GIN, SAGE, RGCN (tunable in hyp_search) |
| CLI params | -- | `--num_relations`, `--num_bases` |

---

### Current Status: CI-Ready via `rgcn-fix-check` Branch

The original PR #47 branch (`add-RGCN`) had a pre-existing bug: `_build_graph_encoder()` referenced `RGCNBasisGNN` which the PR deleted. A separate fix branch `rgcn-fix-check` was created containing only:

1. **Bug fix**: `_build_graph_encoder` maps `"rgcn_basis"` → `SkipLastGNN(conv_type='RGCN')` instead of the deleted class.
2. **Docker upgrade**: Python 3.10 / PyTorch 2.0.1 / PyG 2.x (from context7 docs: PyG 2.3+ drops separate scatter/sparse deps).
3. **Requirements unpinned**: Flexible version ranges compatible with the new stack.

The original `add-RGCN` branch's model changes (custom convs → PyG, R-GCN integration, LayerNorm, BatchNorm) remain untouched. Only infrastructure files changed.

---

## Pull Request #49 — Optimize the Greedy Searching Agent

**Branch**: `optimize-searching`  
**Status**: 🔴 Open (unmerged)  
**Date**: Apr 8, 2026  
**Commits**: 12 (2 unique optimization commits on top of PR #47 architecture)  
**Link**: https://github.com/rejuve-bio/neural-subgraph-matcher-miner/pull/49

---

### For Non-Technical Audience

**What problem did this solve?**

The greedy search agent was the workhorse of the mining pipeline — it discovers subgraph patterns by repeatedly expanding candidate patterns and scoring them. But it was doing this **one candidate at a time**, and each candidate evaluation involved expensive feature preprocessing. For a typical run with 12 trials, 100 neighborhoods, and thousands of candidates per neighborhood, this meant **44 minutes** of runtime.

**What did I change?**

1. **Vectorized scoring**: Instead of scoring one candidate pattern at a time, the code now scores all candidates simultaneously using batched tensor operations — like grading an entire stack of exams at once instead of one by one.

2. **Skipped redundant preprocessing**: Created a lightweight graph batching function (`lightweight_batch_nx_graphs`) that bypasses expensive feature augmentation inside the hot loop. The graphs are already preprocessed — no need to do it again on every candidate evaluation.

3. **Pre-loaded embeddings to GPU**: The dataset's graph embeddings are moved to the GPU once at the start of each trial, not every time they're needed inside the inner loop.

4. **FP16 half-precision**: On CUDA devices, embeddings can use 16-bit floating point (half-precision), which reduces memory bandwidth and accelerates computation with minimal impact on accuracy.

**Results**: Runtime reduced by **over 45%** — from 44 minutes to 24 minutes for 12 trials with default settings.

**Why does this matter?**

- 45% faster search means more experiments per day, faster iteration
- The optimizations are algorithmic (not just hardware-dependent) — they benefit any GPU
- The lightweight batching utility is reusable by other search agents

---

### For Technical Audience

**Motivation**

The greedy search agent's inner loop had three performance bottlenecks:

1. **Per-candidate scoring loop**: `run_greedy_trial()` iterated over candidate frontier nodes one by one, calling `batch_nx_graphs()` and the model's forward pass for each candidate. Each iteration required building a batch of dataset embeddings × candidate embeddings, calling the model, and computing a score.

2. **Expensive graph batching**: `batch_nx_graphs()` in `utils.py` ran the full `FeatureAugmenter` pipeline on every call — converting NetworkX graphs to DeepSnap `Graph` objects, then to `Data`, running feature pre-processing, etc. For candidates that were slight perturbations of already-processed graphs, this was largely redundant work.

3. **Redundant device transfers**: Dataset embeddings were moved to the GPU on every scoring call via `.to(device)` inside the loop, adding device synchronization overhead.

**Unique Contributions**

This PR shares the model architecture changes with PR #47 (replaced custom convs, R-GCN, BatchNorm, enhanced post_mp). Its unique, separate contributions are the greedy search optimizations:

#### 1. Vectorized Candidate Scoring (`subgraph_mining/search_agents.py`)

**Before** (per-node loop):
```python
scores = []
for cand_node, cand_emb in zip(frontier, cand_embs):
    # Build dataset × candidate pairs
    all_embs = torch.stack([torch.cat([cand_emb.to(device), emb.to(device)])
        for emb in worker_embs])
    # Single-pair forward pass
    pred = model(embs[:, :hidden_dim], embs[:, hidden_dim:])
    score = model.predict(pred).mean().item()
    scores.append(score)
best_idx = scores.index(max(scores))
```

**After** (vectorized):
```python
# Stack all candidate embeddings: [n_cand, hidden_dim]
cand_stack = torch.stack(cand_embs).to(device)  # use FP16 if available

# Expand: [n_dataset, n_cand, hidden_dim]
cand_expanded = cand_stack.unsqueeze(0).expand(n_dataset, -1, -1)
emb_expanded = dataset_embs_on_device.unsqueeze(1).expand(-1, n_cand, -1)

# Concatenate and flatten for single forward pass
all_pairs = torch.cat([emb_expanded, cand_expanded], dim=-1)
all_pairs_flat = all_pairs.reshape(-1, 2 * hidden_dim)

# Single batched forward pass
preds = model(all_pairs_flat[:, :hidden_dim], all_pairs_flat[:, hidden_dim:])
scores = model.predict(preds).reshape(n_dataset, n_cand).sum(dim=0)
best_idx = scores.argmax().item()
```

Key improvements:
- **Single model call** instead of `n_cand × n_dataset` calls
- **No Python loop** over candidates — everything is a tensor operation
- **argmax()** instead of building a list and calling `max()`

#### 2. Lightweight Graph Batching (`common/utils.py` — new function)

```python
def lightweight_batch_nx_graphs(graphs, anchors):
    """Batch NetworkX graphs to PyG Data, skipping expensive feature augmentation.
    
    This is the key optimization — called from the greedy search hot loop
    instead of the full batch_nx_graphs() which runs the entire 
    FeatureAugmenter pipeline on every call.
    """
    from deepsnap.graph import Graph as DSGraph
    from deepsnap.batch import Batch
    
    data_list = []
    for g, anchor in zip(graphs, anchors):
        dsg = DSGraph(g)
        dsg.node_feature = dsg.node_feature.float()
        data_list.append(dsg)
    batch = Batch.from_data_list(data_list)
    return batch
```

This function:
- **Skips `FeatureAugmenter`**: The greedy loop's candidate graphs are produced by `extract_neighborhood()` which already produces standardized graphs. Running `batch_nx_graphs()` would call `standardize_graph()` → `FeatureAugmenter.augment()` — redundant since the graph is already augmented.
- **Direct DSGraph construction**: Creates DeepSnap `Graph` objects directly and converts to `Batch` in one step.
- **Called from greedy loop**: `run_greedy_trial()` now dispatches to `lightweight_batch_nx_graphs` for candidate scoring, and falls back to full `batch_nx_graphs` only for the initial dataset embedding generation.

#### 3. Pre-loaded Dataset Embeddings & FP16 Support

```python
# Before: .to(device) inside the hot loop
for cand_node, cand_emb in zip(frontier, cand_embs):
    for emb in worker_embs:
        all_embs.append(torch.cat([cand_emb.to(device), emb.to(device)]))

# After: pre-loaded once, optional FP16
use_half = args.fp16 and torch.cuda.is_available()
dataset_embs_on_device = [emb.to(device) for emb in worker_embs]
if use_half:
    dataset_embs_on_device = [emb.half() for emb in dataset_embs_on_device]
# Inside loop: just index, no .to() calls
```

**Files Changed** (unique to this PR): 2 files, +71 lines, −17 lines

| File | Additions | Deletions | Change |
|---|---|---|---|
| `common/utils.py` | 24 | 2 | Added `lightweight_batch_nx_graphs()` |
| `subgraph_mining/search_agents.py` | 47 | 15 | Vectorized scoring, pre-loaded embs, FP16 |

---

### Performance Impact

| Metric | Before | After | Improvement |
|---|---|---|---|
| Runtime (12 trials, default config) | 44 min | 24 min | **−45%** |
| Scoring calls per candidate | `n_dataset × n_candidates` | 1 batched call | **O(n) → O(1)** |
| Python loop iterations per trial | `n_candidates` | 0 (vectorized) | **Eliminated** |
| Device transfers per trial | `n_candidates × n_dataset` | `n_dataset` | **−99%** |
| Graph batching per trial | Full `FeatureAugmenter` on every call | Lightweight (skip augment) | **2-5× faster per batch** |
| Memory (CUDA with FP16) | FP32 | FP32 or FP16 | **2× reduction with FP16** |

---
