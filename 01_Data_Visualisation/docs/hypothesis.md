# Hypothèses - Analyse des Prix d'Ordinateurs

## Hypothèse principale
**Quels sont les caractéristiques qui influent le plus sur le prix de vente d'un ordinateur ?**

## Hypothèses spécifiques

### H1 : Influence du Processeur
- **Hypothèse** : Les ordinateurs avec des processeurs plus puissants ont des prix plus élevés
- **Variables** : Type de processeur (Intel i3/i5/i7/i9, AMD Ryzen 3/5/7/9)
- **Test** : Analyse de variance (ANOVA) et corrélation
- **Attendu** : Corrélation positive forte

### H2 : Influence de la RAM
- **Hypothèse** : Plus de RAM = prix plus élevé
- **Variables** : Quantité de RAM (4, 8, 16, 32, 64 GB)
- **Test** : Régression linéaire et corrélation de Pearson
- **Attendu** : Relation linéaire positive

### H3 : Influence du Type de Stockage
- **Hypothèse** : Les SSD sont plus chers que les HDD
- **Variables** : Type de stockage (HDD, SSD, NVMe SSD)
- **Test** : Test t de Student et analyse de variance
- **Attendu** : Prix HDD < Prix SSD < Prix NVMe SSD

### H4 : Influence de la Marque
- **Hypothèse** : Certaines marques sont plus chères que d'autres
- **Variables** : Marque (Apple, Dell, HP, Lenovo, Asus, Acer, MSI, Samsung)
- **Test** : Analyse de variance (ANOVA)
- **Attendu** : Apple et MSI plus chers, Acer moins cher

### H5 : Influence de la Taille d'Écran
- **Hypothèse** : Les écrans plus grands augmentent le prix
- **Variables** : Taille d'écran en pouces (13-17")
- **Test** : Corrélation de Pearson et régression linéaire
- **Attendu** : Corrélation positive modérée

## Variables de contrôle
- **Année** : Impact de l'âge sur le prix
- **Taille du stockage** : Impact de la capacité de stockage

## Critères de validation
- **Significativité** : p-value < 0.05
- **Corrélation** : |r| > 0.3 pour une corrélation modérée
- **Effet** : Taille d'effet (Cohen's d) > 0.2
