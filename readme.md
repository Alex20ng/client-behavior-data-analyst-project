# Ce projet d'Analyse de donnees s'articule sur le comportements des clients ainsi que leur performance des différentes campagnes marketing menées par une campagnie donnée.

## Modifier les types cohérents de donnees
Le dataset ci-présent comportait des incohérences dans le type de certaines données

## 1. Evaluer la qualité des données
Après analyse, il en ressort que:
*  Notre dataset contient au total *24* valeurs manquantes, toutes dans la colonne **Income**.

* Ainsi que plusieurs valeurs abérrantes dont:
    * 3 dans la colonne **Age**
    * 8 dans la colonne **Income**
    * 35 dans la colonne **MntWines**
    * 227 dans la colonne **MntFruits**
    * 175 dans la colonne **MntMeatProducts**
    * 223 dans la colonne **MntFishProducts**
    * 86 dans la colonne **NumDealsPurchases**
    * 4 dans la colonne **NumWebPurchases**
    * 23 dans la colonne **NumCatalogPurchases**
    * 8 dans la colonne **NumWebVisitsMonth**

* Par ailleur, notre dataset ne contient pas de doublons
* On a remarqué dans le champs **Marital_Status** des reponses incoherentes tels que:
    * YOLO
    * Absurd

d'autant plus il y'avait des reponses designant la même chose tels que:
    - *Alone et Single*
    - *Married et Together* 

Pour y remédier on a dû fusionner les réponses synonymes et supprimer les réponses incohérentes.
### Règles de nettoyage

* Les valeurs manquantes numériques seront remplacées par la médiane
* Vu le nombre considérable de valeurs abérrantes, nous allons normaliser les données et utiliser la transformation logarithmique **y = log(x + 1)**

## 2. Analyser les facteurs influençant les achats en ligne

Dans le but d'identifier les facteurs influençant les achats en ligne, il sied d'effectuer le test de **Pearson** pour les facteurs numeriques et celui de **Kruskal-Wallis** pour les facteurs categoriels. Nous soupçonnons que les différents facteurs capable d'influencer les achats en ligne sont: **l'age, le niveau educatifs, le statut maritime, le revenu annuel,le nombre d'enfants et d'adolescents et le pays de residence**
