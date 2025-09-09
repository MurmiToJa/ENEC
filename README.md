#  Analiza Danych o Egzoplanetach

Ten projekt to moja przygoda z analizą danych, zrealizowana w ramach nauki i rozwijania umiejętności. Wykorzystałem publicznie dostępny zbiór danych o egzoplanetach z danych NASA.

Przeszedłem przez cały proces: od pobrania i wyczyszczenia danych, przez zapis do bazy SQLite, aż po prostą analizę i wizualizację w Jupyter Notebook. Dodatkowo, pobawiłem się trochę uczeniem maszynowym, grupując planety za pomocą K-Means, oraz spróbowałem oszacować, które z nich mogą znajdować się w tzw. "strefie zdatnej do życia".

## Kluczowe etapy projektu

*   **Pobieranie i czyszczenie danych (ETL):** Dane zostały pobrane z archiwum NASA, wyczyszczone, a najważniejsze kolumny załadowane do bazy danych SQLite.
*   **Analiza i wizualizacja:** W notatniku starałem się odpowiedzieć na kilka pytań:
    *   Jakie są najskuteczniejsze metody odkrywania planet?
    *   Jak zmieniała się liczba odkryć na przestrzeni lat?
    *   Jakie rozmiary mają najczęściej odkrywane planety?
*   **Strefa zdatnej do życia:** Oszacowanie, które planety krążą w odległości pozwalającej na istnienie wody w stanie ciekłym.
*   **Uczenie maszynowe:** Automatyczne grupowanie planet na podstawie ich cech (masa, promień, orbita) przy użyciu algorytmu K-Means.


## 🛠️ Użyte technologie

*   **Język:** Python
*   **Biblioteki:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `sqlalchemy`, `jupyterlab`
*   **Baza Danych:** `SQLite`
*   **Środowisko:** `Jupyter Notebook`

## ⚙️ Jak to uruchomić?

### Wymagania

*   Python 3.8+
*   Git

### Instalacja

1.  **Sklonuj repozytorium:**
    ```bash
    git clone https://github.com/MurmiToJa/ENEC.git
    cd do folderu
    ```

2.  **Stwórz i aktywuj wirtualne środowisko:**
    ```bash
    # Utwórz środowisko
    python -m venv venv

    # Aktywuj je (Windows)
    .\venv\Scripts\activate
    ```
    *Dla Linux/macOS użyj `source venv/bin/activate`*

3.  **Zainstaluj potrzebne pakiety:**
    Wszystkie zależności powinny być w pliku `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Uruchom Jupyter Lab:**
    ```bash
    jupyter lab
    ```
    Otworzy się nowa karta w przeglądarce.

5.  **Otwórz notebook:**
    Znajdź plik `.ipynb` w przeglądarce plików po lewej stronie i go otwórz. Komórki możesz odpalać za pomocą `Shift + Enter`.

### Co dalej?
*   Poprawa wykresów
*   Dodanie więcej różnych pytań z zakresu planet itp
*   Coś jeszcze się wymyśli