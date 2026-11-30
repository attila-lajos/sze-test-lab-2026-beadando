# sze-test-lab-2026-beadando

[![CI](https://github.com/attila-lajos/sze-test-lab-2026-beadando/actions/workflows/ci.yaml/badge.svg)](https://github.com/attila-lajos/sze-test-lab-2026-beadando/actions/workflows/ci.yaml)

## Projekt beállítása

- Nyisd meg a Visual Studio Code alkalmazást
- Nyiss egy új terminált és válaszd ki a git bash opciót
- Forkold ezt a GitHub repository-t, majd klónozhatod a helyi gépedre: [Github projekt](https://github.com/attila-lajos/sze-test-lab-2026-beadando/tree/main)

``` bash
git clone https://github.com/<felhasznalo>/sze-test-lab-2026-beadando/tree/main
```

### Környezet és függőségek telepítése

Nyiss meg egy terminált és futtasd a következő parancsokat, amivel létrehozunk egy python virtuális környezetet és telepítjuk a szükséges csomagokat.

```bash
# Hozz létre és aktiválj egy virtuális környezetet
python3 -m venv venv
#Windows
source venv/Scripts/activate
#Mac/Linux
source ./venv/bin/activate

# Telepítsd a szükséges könyvtárakat
pip install -r requirements.txt
```

## Feladatok

### 1. TDD és BDD Teszt fejlesztés
Teszek a `.\tests` mappában implemtálva.

Tesztek lokális futtatása:
``` bash
pytest
```

### 1.1 BDD tesztek
Feature-ok a `.\tests\feature` mappákban definiálva:
```bash

.
└── tests
    └── feature
        ├── increase_sum.feature
        └── retrieve_sum.feature
```

BDD tesztek:

```bash
.
└── tests
    ├── test_increase_sum.py
    └── test_retrieve_sum.py
```

### 1.2 TDD teszt

```bash
.
└── tests
    └── test_app.py
```

### 2. Implementáció

```bash

.
└── app.py
```

### 3. API Teszt fejlesztés
Postman json:
```bash
.
└── Beadandó.postman_collection.json
```

Eredmény:
![alt text](postman_result.png)


### 4. UI Tesztelés

```bash
.
└── tests
    └── test_ui.py
```

### 5. Terheléses Tesztelés (Load Test)
![alt text](locust.png)
## Beadandó Tartalma

1. ✅ Alkalmazás forráskódja (pl. app.py, requirements.txt).
2. ✅ Webes felület (index.html).
3. ✅ Unit és BDD tesztek (pl. test_app.py, features/ mappa).
4. ✅ UI tesztek (test_ui.py).
5. ✅ prompt.txt: Az AI-generáláshoz használt promptok és linkek.
6. ✅ postman_collection.json: Az exportált Postman collection. (vagy azonos célú fájl)
7. ✅ locustfile.py (vagy azonos célú szkript): A terheléses teszt szkriptje.
8. ✅ Egy README.md fájl, amely leírja az alkalmazás és a tesztek futtatásának lépéseit és a teszt riportokat.