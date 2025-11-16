# mystacklib: Internal Modular AI Utility Library

## 📦 Overview

`mystacklib` is a scalable, production-ready internal library designed to expose modular AI and utility services (NLP, Vision, Time-Series, etc.) to other service teams via importable modules or APIs.

---

## 📁 Folder Structure & Descriptions

```bash
mystacklib/
├── __init__.py                     # Makes mystacklib a package
├── config/                         # Configuration and environment settings
│   └── settings.py                 # Global model names, API keys, etc.
├── core/                           # Shared utilities (native Python helpers)
│   ├── __init__.py
│   └── tools.py                    # os, re, datetime utilities
├── data/                           # Data handling with pandas and numpy
│   ├── __init__.py
│   ├── dataframe.py                # pandas wrappers
│   └── array.py                    # numpy wrappers
├── models/                         # ML/DL-related modules
│   ├── __init__.py
│   ├── transformers/               # Hugging Face Transformers
│   │   ├── __init__.py
│   │   ├── loader.py               # Load models (T5, Bart, Pegasus)
│   │   └── pipelines.py            # Inference pipelines
│   └── torch/
│       ├── __init__.py
│       └── torchutils.py           # Torch-related helpers
├── vision/                         # Computer vision services
│   ├── __init__.py
│   ├── detector.py                 # YOLOv8 (ultralytics) wrappers
│   └── utils.py                    # OpenCV utilities (resize, preprocess)
├── api/                            # FastAPI-based REST API (optional)
│   ├── __init__.py
│   ├── main.py                     # FastAPI app instance
│   └── routes/
│       ├── __init__.py
│       ├── nlp.py                  # Expose NLP endpoints
│       ├── vision.py               # Expose CV endpoints
│       └── data.py                 # Expose pandas/numpy endpoints
├── requirements.txt                # All required Python libraries
├── Dockerfile                      # Docker setup for containerized deployment
└── README.md                       # Project overview and usage
```

---

## 🔧 Key Module Descriptions

### 1. `core/tools.py`

Wraps useful native Python libraries like:

* `os`: file and directory utilities
* `re`: regex helpers
* `datetime`: date/time formatting helpers

### 2. `data/`

* `dataframe.py`: reusable pandas DataFrame operations
* `array.py`: reusable numpy array utilities

### 3. `models/transformers/`

* `loader.py`: load pre-trained models like T5, Bart, Pegasus
* `pipelines.py`: expose summarization, QA, etc. via `pipeline()`

### 4. `models/torch/`

Reusable Torch utilities (e.g., tensor ops, model loading)

### 5. `vision/`

* `detector.py`: Ultralytics YOLOv8 detection logic
* `utils.py`: image I/O and preprocessing via OpenCV

### 6. `api/`

FastAPI-based REST endpoints for each service type (optional for non-API use cases).

---

## ✅ Libraries Supported (for now)

* `os`, `datetime`, `re`
* `pandas`, `numpy`
* `torch`
* `transformers` (t5-base/small, distilbart, pegasus)
* `opencv-python`
* `ultralytics`

---

## 📦 Usage Modes

1. **Import directly** into services as a Python package
2. **Run as REST API** via `FastAPI + Uvicorn`
3. **Deploy via Docker** in a containerized environment

---

## 🔄 Scalable Design

This structure supports future plug-in modules like:

* `timeseries/` for forecasting models
* `cli/` for command-line tools
* `monitoring/` for logging, alerting

---

## 📩 Contact

For module integrations or API extensions, reach out to the core `mystacklib` team.

---
