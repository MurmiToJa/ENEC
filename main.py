# --- Podstawowe biblioteki do analizy danych ---
import pandas as pd
import numpy as np

# --- Biblioteki do wizualizacji ---
import matplotlib.pyplot as plt
import seaborn as sns

# --- Biblioteki do obsługi bazy danych ---
from sqlalchemy import create_engine

# --- Ustawienia wizualizacji ---
sns.set_theme(style="whitegrid", palette="viridis")


print("Biblioteki zostały zaimportowane pomyślnie.")

# Ścieżka do pliku z danymi (upewnij się, że jest poprawna)
file_path = 'data/exoplanets.csv'

# Wczytanie danych
try:
    df_raw = pd.read_csv(file_path)
    print(f"Pomyślnie wczytano zbiór danych. Liczba wierszy: {len(df_raw)}, Liczba kolumn: {len(df_raw.columns)}")
except FileNotFoundError:
    print(f"Błąd: Plik '{file_path}' nie został znaleziony. Sprawdź ścieżkę.")

# Wyświetlenie pierwszych 5 wierszy, aby zobaczyć strukturę
df_raw.head()