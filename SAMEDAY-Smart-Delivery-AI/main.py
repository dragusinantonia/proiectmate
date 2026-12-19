"""One-command project runner."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from generate_data import generate_dataset
from train import run_training

if __name__ == "__main__":
    generate_dataset(output=str(Path(__file__).resolve().parent/"data"/"synthetic_delivery_data.csv"))
    run_training()
