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

### Règles de nettoyage