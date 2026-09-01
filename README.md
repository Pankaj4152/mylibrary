# mylibrary - Model Caching & GPU Resource Management

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PyTorch-2.0+-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Hugging_Face-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" />
  <img src="https://img.shields.io/badge/FastAPI-0.104-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/CUDA-GPU_Accelerated-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="CUDA" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License" />
</p>

> **Production-Grade Model Caching, GPU Memory Management & Computer Vision Framework**

`mylibrary` is a comprehensive Python framework designed for efficient model caching, PyTorch GPU memory garbage collection, thread-safe inference concurrency, and computer vision pipelines for production ML microservices.

---

## 🎯 Key Features

- 🧠 **Smart Model Caching**: In-memory caching mechanisms using `@lru_cache` and custom model managers for Hugging Face Transformers & Deep Learning models.
- ⚡ **GPU Memory Optimization**: Automated PyTorch cache flushing (`torch.cuda.empty_cache()` & `torch.cuda.ipc_collect()`) to prevent VRAM fragmentation and Out-Of-Memory (OOM) errors.
- 🔒 **Thread & Process Safety**: Thread-safe locks for multi-threaded FastAPI servers and Gunicorn process isolation patterns.
- 👁️ **Vision Processing Pipeline**: Modular computer vision sub-packages located in `Library/vision/`.
- 🌐 **FastAPI Integration**: Production patterns for non-blocking async ML inference endpoints.

---

## 🏗️ Architecture & Submodule Overview

```
mylibrary/
├── Library/
│   ├── core/                           # Base model loader, GPU memory manager & cache handlers
│   ├── models/                         # ML Model architectures & Hugging Face pipeline wrappers
│   ├── vision/                         # Computer vision & image preprocessing pipelines
│   ├── api/                            # FastAPI routes & request validation schemas
│   ├── config/                         # CUDA memory limits & environment configs
│   └── requirements.txt                # ML framework dependencies (PyTorch, Transformers, FastAPI)
├── test.py                             # Benchmarking & unit tests for memory caching
└── README.md                           # Comprehensive documentation & architecture guide
```

---

## 1. **What is Model Caching?**

Model caching is the practice of **loading a machine learning model into memory once** (for example, at server startup or at the first request), and **reusing** that instance for all subsequent predictions, rather than reloading it from disk or re-initializing it for every request.

**Why is this important?**

| Benefit         | Explanation                                                                 |
|-----------------|-----------------------------------------------------------------------------|
| Performance     | Loading models (especially large ones) from disk is slow and resource-heavy. |
| Scalability     | Repeatedly loading models can exhaust CPU/GPU memory.                       |
| Cost            | Efficient resource use cuts down server/cloud costs.                        |

---


## 2. **Basic In-Memory Caching**

### Example: `@lru_cache` for Simple APIs

```python
from functools import lru_cache
from transformers import pipeline

@lru_cache(maxsize=1)
def get_t5_pipeline():
    return pipeline("summarization", model="t5-small")
```

**Explanation:**
- `@lru_cache(maxsize=1)`: Decorator that caches the function output. Here, only one model instance is kept in memory.
- `pipeline("summarization", model="t5-small")`: Loads the Hugging Face summarization pipeline.
- Whenever you call `get_t5_pipeline()`, it will return the cached model, not reload it.

**When to use:**  
For single-threaded scripts, low-traffic APIs, or situations where only one model/version is used at a time.

---

## 3. **Advanced Caching & Resource Management**

### A. **GPU Memory Management with PyTorch**

#### Problem

PyTorch (and other DL frameworks) may not always release GPU memory immediately after use. Fragmented or stale GPU memory can accumulate, especially when swapping models, handling large batches, or running in multi-process environments (like with Gunicorn).

#### Solution & Code

```python
import torch

def clear_gpu_memory():
    torch.cuda.empty_cache()       # Releases unused cached memory held by PyTorch for performance
    torch.cuda.ipc_collect()       # Releases inter-process GPU memory (used in multi-process setups)
```

**Line-by-line Explanation:**
- `import torch`: Import PyTorch library.
- `torch.cuda.empty_cache()`: Frees memory cached by PyTorch that is no longer needed. *Note*: This doesn't free memory held by Python objects; only unreferenced memory.
- `torch.cuda.ipc_collect()`: Collects and frees memory used for communication between different processes (useful when using Gunicorn or multiprocessing).

**When to use:**  
After large inference jobs, before/after model swapping, or as part of cleanup routines to prevent Out Of Memory (OOM) errors.

---

### B. **Thread-Safe Singleton Pattern**

#### Problem

In multi-threaded servers (e.g., FastAPI with Uvicorn), multiple threads may attempt to load the model at the same time, leading to:
- Race conditions (multiple threads loading at once)
- Duplicate memory usage
- Crashes or unpredictable behavior

#### Solution & Code

```python
import threading
from transformers import pipeline

class ModelSingleton:
    _instance = None
    _lock = threading.Lock()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:  # Double-checked locking
                    cls._instance = pipeline("summarization", model="t5-small")
        return cls._instance
```

**Line-by-line Explanation:**
- **threading.Lock()**: Creates a lock to make sure that only one thread can initialize the model at a time.
- **_instance**: Stores the loaded model instance.
- **Double-checked locking**: Checks twice (before and after acquiring the lock) to ensure only one instance is created, even with multiple concurrent threads.
- **get_instance()**: Always returns the same model instance, loading it on first access if needed.

**Usage:**

```python
model = ModelSingleton.get_instance()
output = model("Text to summarize")
```

**When to use:**  
In multi-threaded environments where you want one shared model in memory.

---

### C. **Model Pooling (for High Concurrency)**

#### Problem

- Hugging Face pipelines are not thread-safe.
- A single shared instance can become a bottleneck under heavy concurrent load (e.g., many API requests).

#### Solution & Code

```python
from queue import Queue
from transformers import pipeline

# Preload a pool with N model instances
model_pool = Queue(maxsize=3)
for _ in range(3):
    model_pool.put(pipeline("summarization", model="t5-small"))

def get_model_from_pool():
    return model_pool.get()  # Blocks if no models are available

def return_model_to_pool(model):
    model_pool.put(model)
```

**Line-by-line Explanation:**
- **Queue(maxsize=3)**: Prepares a thread-safe queue that holds three model instances (can adjust for your hardware).
- **model_pool.put(pipeline(...))**: Loads and places three independent model instances into the pool.
- **get_model_from_pool()**: Removes and returns a model from the pool. Blocks/waits if all models are in use.
- **return_model_to_pool(model)**: Puts a model back into the pool after use.

**Usage:**

```python
model = get_model_from_pool()
try:
    output = model("Text to summarize")
finally:
    return_model_to_pool(model)
```
- **try-finally**: Guarantees the model is returned to the pool even if an exception occurs.

**When to use:**  
For high-throughput APIs where you want multiple requests to run inference in parallel.

---

## 4. **When Should You Use Each Pattern?**

| Scenario                          | Recommended Strategy             | Why?                                 |
|------------------------------------|----------------------------------|--------------------------------------|
| Small script or CLI tool           | `@lru_cache` or global variable  | Simple, no concurrency issues        |
| API server (multi-threaded)        | Thread-safe Singleton Pattern    | Avoids race conditions, saves RAM    |
| High-concurrency web service       | Model Pooling                    | Supports parallel inference          |
| GPU memory issues                  | Use `torch.cuda.empty_cache()`   | Prevents OOM and memory leaks        |
| Multi-process environment (Gunicorn)| Add `torch.cuda.ipc_collect()`  | Cleans up IPC memory                 |
| Dynamic multi-model serving        | Dynamic loading + pooling        | Loads/caches models as needed        |

---

## 5. **Best Practices & Tips**

- **Limit Cache Size:** Only cache as many models as needed to prevent exhausting memory/GPU.
- **Monitor Resources:** Use `nvidia-smi`, `torch.cuda.memory_allocated()`, or cloud dashboards to monitor resource usage.
- **Cleanup on Shutdown:** For FastAPI, use `@app.on_event("shutdown")` to free model resources.
- **Dynamic Model Loading:** If serving multiple model versions, load on-demand and cache or pool them.
- **Thread/Process Safety:** Never use Hugging Face pipelines across threads without protection (use singleton or pool).
- **Resource Monitoring:** Track memory usage, model load times, and set up alerts for spikes or OOM events.
- **Always Return to Pool:** Use `try-finally` or context managers to avoid model leaks in pools.
- **Avoid Model Reloads:** Only reload models when configuration or model version changes.
- **Testing:** Test your setup with simulated load to catch resource leaks or bottlenecks.

---

## 6. **Example: Combining These in a FastAPI App**

Below is a conceptual example showing how you might combine these patterns in a FastAPI app:

```python
from fastapi import FastAPI, Request
from queue import Queue
from transformers import pipeline
import torch

app = FastAPI()

# Model Pooling Example
model_pool = Queue(maxsize=3)
for _ in range(3):
    model_pool.put(pipeline("summarization", model="t5-small"))

@app.post("/summarize")
async def summarize(request: Request):
    data = await request.json()
    text = data["text"]
    model = get_model_from_pool()
    try:
        summary = model(text)
        return {"summary": summary}
    finally:
        return_model_to_pool(model)

@app.on_event("shutdown")
def cleanup_models():
    clear_gpu_memory()
```

**Explanation:**
- Models are loaded at startup and placed in a pool.
- Each API request borrows a model and returns it after use.
- On shutdown, GPU memory is cleared.

---

## 7. **References**

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers/index)
- [PyTorch CUDA Semantics](https://pytorch.org/docs/stable/notes/cuda.html)
- [FastAPI Deployment Patterns](https://fastapi.tiangolo.com/deployment/)
- [Python threading and multiprocessing docs](https://docs.python.org/3/library/threading.html)
- [nvidia-smi tool (monitoring GPU)](https://developer.nvidia.com/nvidia-system-management-interface)

---

## 8. **Source Chat Guidance (Context)**

This document was created as a comprehensive answer to the following requests:
- "Explain model caching, why it's important, and how to do it."
- "Show code for advanced resource management: GPU memory, thread-safety, pooling."
- "Explain each pattern and code line-by-line, including use-cases, rationale, and pitfalls."
- "Provide best practices for scalable, production-grade ML APIs."
- "Summarize all details in a single, well-structured Markdown document."

---

## 9. **Summary Table**

| Pattern         | Use-case            | Pros                                       | Cons                    |
|-----------------|---------------------|--------------------------------------------|-------------------------|
| lru_cache       | Simple API or script| Fast, easy, minimal code                   | Not thread-safe         |
| Singleton (lock)| Threaded API        | Safe, low RAM, one model per process       | No parallel inference   |
| Model Pool      | High concurrency    | Parallel inference, safe                   | More memory used        |
| GPU mgmt funcs  | Any with GPU        | Prevents OOM, more stable                  | Manual calls needed     |

---

