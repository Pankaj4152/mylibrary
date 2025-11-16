```plaintext
+-----------------------------------------------------------------------------------+
|                                   ML Library                                      |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|   +------------------+          +-------------------+     +-------------------+   |
|   |    data/         |          |     models/       |     |  training/        |   |
|   |------------------|          |-------------------|     |-------------------|   |
|   | - loaders.py     | <------> | - base.py         | <--> | - trainer.py      |   |
|   | - augment.py     |          | - cnn.py          |     | - callbacks.py    |   |
|   | - split.py       |          | - resnet.py       |     |                   |   |
|   +------------------+          +-------------------+     +-------------------+   |
|          |                                                            |           |
|          |                                                            |           |
|   +------------------+                   +------------------+         |           |
|   |   image/         |                   |    nlp/          |         |           |
|   |------------------|                   |------------------|         |           |
|   | - desc.py        |                   | - tokenization.py|         |           |
|   | - classify.py    |                   | - text_model.py  |         |           |
|   +------------------+                   +------------------+         |           |
|          |                                                           |            |
|          v                                                           v            |
|   +------------------+          +-------------------+     +-------------------+   |
|   | inference.py     | <------> |  metrics.py       | <--> | visualization.py  |   |
|   +------------------+          +-------------------+     +-------------------+   |
|                                                                                   |
|   +------------------+         +------------------+      +-------------------+    |
|   | config.py        |         | utils.py         |      | deployment.py     |    |
|   +------------------+         +------------------+      +-------------------+    |
|                                                                                   |
+-----------------------------------------------------------------------------------+

Legend:
<--> : Direct interaction or dependency between modules

Key Flows:
- data/ provides data to models/ and image/, nlp/
- models/ are trained by training/ and used by inference.py
- metrics.py evaluates models (used by training/ and inference.py)
- visualization.py displays data, metrics, and results
- deployment.py handles exporting and serving trained models
- config.py and utils.py are used throughout the library
```