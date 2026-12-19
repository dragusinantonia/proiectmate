# SAMEDAY Smart Delivery AI
## Predicția timpului de livrare și identificarea riscului de întârziere cu ajutorul inteligenței artificiale

**Tipul lucrării:** proiect aplicativ – matematică, statistică și inteligență artificială  
**Studiu de caz:** SAMEDAY (context de afaceri; fără afiliere cu firma)  
**Autor:** ................................................  
**Disciplina / grupa:** ..................................  
**Data:** ..................................................

---

## 1. Rezumat
Proiectul propune un prototip educațional care estimează durata unei livrări și clasifică riscul ca aceasta să depășească termenul estimat cu mai mult de 15 minute. Soluția folosește un set de date sintetic, creat exclusiv pentru demonstrație, și două modele Random Forest: unul de regresie și unul de clasificare. Componenta matematică include reprezentarea datelor sub formă de matrice și estimarea coeficienților prin metoda celor mai mici pătrate (OLS), folosind pseudoinversa.

## 2. Prezentarea companiei și contextul problemei
SAMEDAY este un operator de curierat care oferă servicii de livrare la adresă și prin rețeaua easybox. Într-un proces logistic, respectarea termenelor depinde de distanță, trafic, condiții meteo, volumul de colete, organizarea rutelor și capacitatea operațională. Întârzierile pot afecta experiența clienților și pot crește efortul echipelor de suport.

Datele publice ANCOM pentru piața serviciilor poștale din România indică existența unui volum important de reclamații privind nerespectarea termenelor de livrare. Aceste statistici sunt la nivelul pieței, nu reprezintă performanța SAMEDAY și nu trebuie atribuite companiei.

## 3. Problema formulată
Problema tehnică este estimarea din timp a duratei unei livrări și identificarea situațiilor în care durata reală ar putea depăși durata promisă cu peste 15 minute. Un sistem predictiv ar putea oferi dispecerilor un semnal de avertizare pentru verificare și intervenție. Proiectul nu presupune că firma nu deține deja sisteme de tracking; propune un modul predictiv complementar.

## 4. Datele utilizate
În lipsa accesului autorizat la datele operaționale ale companiei, proiectul folosește 2.500 de observații sintetice generate programatic. Variabilele sunt: distanța în kilometri, nivelul traficului, vremea, numărul de colete de pe rută, ora plecării, tipul zonei, ziua săptămânii și durata promisă. Variabila-țintă pentru regresie este durata efectivă simulată în minute. Pentru clasificare, eticheta este 1 dacă întârzierea simulată depășește 15 minute și 0 în caz contrar.

Datele sintetice permit reproducerea experimentului, dar nu pot demonstra performanța într-o operațiune reală. Scorurile trebuie interpretate numai în raport cu mecanismul de generare al datelor.

## 5. Componenta matematică
### 5.1. Reprezentarea matriceală
Datele pot fi reprezentate printr-o matrice de caracteristici X și un vector-țintă y. Pentru demonstrația OLS, matricea de proiectare include o coloană de 1 pentru intercept și trei predictori numerici: distanța, numărul de colete și durata promisă.

### 5.2. Metoda celor mai mici pătrate
Coeficienții sunt estimați prin:
\[
\hat{\beta}=(X^T X)^+X^T y
\]
unde \((X^T X)^+\) este pseudoinversa Moore–Penrose. Pseudoinversa este preferată pentru stabilitate numerică și pentru a evita eșecul în cazul unei matrice singulare sau slab condiționate.

### 5.3. Interpretare statistică
Coeficienții OLS arată asocierea liniară estimată între fiecare predictor și durata livrării, ținând ceilalți predictori constanți în model. Ei nu demonstrează relații cauzale. Random Forest este folosit ulterior pentru a surprinde relații neliniare și interacțiuni între variabile.

## 6. Modelele AI
### 6.1. Regresie
Modelul RandomForestRegressor estimează durata livrării în minute. Setul este împărțit aleator în 80% date de antrenare și 20% date de testare, cu seed fix pentru reproductibilitate. Variabilele numerice sunt imputate cu mediana și scalate; variabilele categorice sunt imputate cu categoria cea mai frecventă și codificate one-hot.

### 6.2. Clasificare
Modelul RandomForestClassifier estimează dacă întârzierea depășește 15 minute. Se folosește ponderarea claselor pentru a reduce efectul dezechilibrului. Ieșirea include clasa prezisă și probabilitatea estimată pentru clasa de întârziere.

## 7. Evaluarea modelelor
Pentru regresie se calculează:
- **MAE** – eroarea absolută medie, exprimată în minute;
- **RMSE** – rădăcina erorii pătratice medii, care penalizează mai mult erorile mari;
- **R²** – proporția variației țintei explicată de model.

Pentru clasificare se calculează accuracy, precision, recall și F1-score, împreună cu matricea de confuzie. Valorile efective se generează la rularea `python main.py` și sunt salvate în directorul `outputs/`. Nu se fixează în raport rezultate inventate sau garantate.

## 8. Interpretarea utilizării în activitatea logistică
Într-un scenariu ipotetic, un colet are o durată promisă de 100 de minute, iar datele despre rută indică trafic ridicat și un număr mare de colete. Modelul poate estima o durată mai mare și poate semnala un risc ridicat. Dispecerul verifică alerta și decide dacă este posibilă reordonarea livrărilor sau redistribuirea unei părți din volum. Dacă termenul nu poate fi respectat, compania poate lua în considerare informarea clientului conform procedurilor sale.

Modelul nu trebuie să modifice automat rutele fără constrângeri operaționale, validare și supraveghere umană.

## 9. Limitări și aspecte etice
1. Datele sunt sintetice și nu reprezintă livrări reale.
2. Traficul și vremea sunt categorii simulate, nu fluxuri live.
3. Un split aleator poate produce estimări optimiste; într-o implementare reală este necesară validare temporală.
4. Rezultatele pot varia în funcție de sezon, regiune și schimbări operaționale.
5. Orice integrare reală ar necesita autorizarea accesului la date, minimizarea datelor personale, securitate, evaluare GDPR și monitorizarea biasului.
6. Predicțiile sunt suport decizional, nu instrucțiuni automate.

## 10. Concluzii
Prototipul demonstrează cum metodele matematice, statistica și învățarea automată pot fi combinate pentru a estima timpul de livrare și pentru a semnala riscul de întârziere. Valoarea practică potențială constă în avertizarea mai timpurie și prioritizarea verificărilor. Pentru a evalua utilitatea reală, ar fi necesar un pilot cu date reale, autorizate și evaluate pe perioade viitoare față de cele de antrenare.

## 11. Bibliografie orientativă
- SAMEDAY, informații publice despre companie și servicii: https://sameday.ro/
- ANCOM, rapoarte și studii privind piața serviciilor poștale: https://www.ancom.ro/
- scikit-learn, User Guide: https://scikit-learn.org/stable/user_guide.html
- NumPy, Linear algebra: https://numpy.org/doc/stable/reference/routines.linalg.html
- Breiman, L. (2001), Random Forests, *Machine Learning*, 45, 5–32.

**Notă:** Lucrarea este un prototip educațional independent și nu este un produs oficial SAMEDAY.
