# Downloaded Datasets

This directory contains local datasets for the research project. Data files are excluded from git by `datasets/.gitignore`; only documentation, summaries, and small samples should be committed.

## Dataset 1: alalfi/SupplyChainDataset

### Overview
- Source: Hugging Face `alalfi/SupplyChainDataset`
- Local path: `datasets/alalfi_supply_chain_dataset/`
- Size: 180,519 rows, about 116 MB on disk
- Format: Hugging Face Dataset saved to disk
- Task fit: SCM operations analysis, delivery risk, order status, order profitability, shipment timing
- Splits: train 180,519
- License: Not clearly declared in the dataset metadata

### Download Instructions
```python
from datasets import load_dataset
dataset = load_dataset("alalfi/SupplyChainDataset")
dataset.save_to_disk("datasets/alalfi_supply_chain_dataset")
```

### Loading
```python
from datasets import load_from_disk
dataset = load_from_disk("datasets/alalfi_supply_chain_dataset")
```

### Sample Data
Examples are saved in `datasets/alalfi_supply_chain_dataset/samples/sample.json`.

### Notes
- Contains customer fields and operational fields. For experiments, avoid exposing or modeling personal identifiers unless required.
- Useful for prompt tasks where agents must reason about delivery risk, shipping mode, order status, and profitability.

## Dataset 2: sebdg/supply_chain_q_a

### Overview
- Source: Hugging Face `sebdg/supply_chain_q_a`
- Local path: `datasets/sebdg_supply_chain_q_a/`
- Size: 1,339 rows, about 0.4 MB on disk
- Format: Hugging Face Dataset saved to disk
- Task fit: SCM question answering, instruction following, prompt-behavior tests
- Splits: train 1,339
- License: Not clearly declared in the dataset metadata

### Download Instructions
```python
from datasets import load_dataset
dataset = load_dataset("sebdg/supply_chain_q_a")
dataset.save_to_disk("datasets/sebdg_supply_chain_q_a")
```

### Loading
```python
from datasets import load_from_disk
dataset = load_from_disk("datasets/sebdg_supply_chain_q_a")
```

### Sample Data
Examples are saved in `datasets/sebdg_supply_chain_q_a/samples/sample.json`.

### Notes
- Useful for testing whether agent prompts preserve SCM domain assumptions across repeated trials.

## Dataset 3: Johnygiya/Walmart_inventory_2024

### Overview
- Source: Hugging Face `Johnygiya/Walmart_inventory_2024`
- Local path: `datasets/walmart_inventory_2024/`
- Size: 5,100 rows, about 0.45 MB on disk
- Format: Hugging Face Dataset saved to disk
- Task fit: Inventory decisions, restocking scenarios, demand and price context
- Splits: train 5,100
- License: Not clearly declared in the dataset metadata

### Download Instructions
```python
from datasets import load_dataset
dataset = load_dataset("Johnygiya/Walmart_inventory_2024")
dataset.save_to_disk("datasets/walmart_inventory_2024")
```

### Loading
```python
from datasets import load_from_disk
dataset = load_from_disk("datasets/walmart_inventory_2024")
```

### Sample Data
Examples are saved in `datasets/walmart_inventory_2024/samples/sample.json`.

### Notes
- Small enough for rapid experiment prototyping.
- Columns include store, region, product, inventory level, units sold, price, and last restock date.

## Validation

All three datasets were loaded via `datasets.load_dataset`, saved to disk, counted, and sampled. A machine-readable summary is in `datasets/dataset_summary.json`.
