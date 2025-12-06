import os
from pathlib import Path

import pandas as pd
import numpy as np

from .utils.text_utils import *

# fetch và lưu csv

if not Path("data\\Resume-Screening-Dataset.csv").exists():
    df = pd.read_csv("hf://datasets/AzharAli05/Resume-Screening-Dataset/dataset.csv")
    df.reset_index(inplace=True)

    df.to_csv("data\\Resume-Screening-Dataset.csv")
else:
    df = pd.read_csv("data\\Resume-Screening-Dataset.csv")
