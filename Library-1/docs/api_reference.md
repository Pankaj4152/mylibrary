# API Reference for mystacklib

## Transformers Module

### Summarization Functions

- `summarize_with_t5(text: str, **kwargs) -> str`
- `summarize_with_bart(text: str, **kwargs) -> str`
- `summarize_with_pegasus(text: str, **kwargs) -> str`
- `summarize(text: str, model: str = "t5", **kwargs) -> str`

### Custom Pipeline Functions

- `get_custom_pipeline(task: str, model_name: str, **kwargs) -> Pipeline`

## Vision Module

- `YOLODetector.detect(image_path: str) -> List[Dict]`
- `resize_image(image_path: str, width: int, height: int) -> Any`

## Core Module

- `get_logger(name: str) -> logging.Logger`
- `verify_api_key(x_api_key: str) -> None`

## Data Module

- `DataFrameHandler.load_csv(filepath: str, **kwargs) -> pd.DataFrame`
- `ArrayUtils.normalize(array: np.ndarray) -> np.ndarray`

---

See module docs for more details and usage examples.