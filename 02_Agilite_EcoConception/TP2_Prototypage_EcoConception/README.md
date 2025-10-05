# TP2 - Prototypage & Éco-conception

## Objectif
Créer un prototype de landing page sur Figma et l'adapter pour respecter les principes d'éco-conception.

## Checklist
- [x] User Stories créées (TP1)
- [ ] Créer un prototype de landing page sur Figma
- [ ] Réduire les images et optimiser les médias
- [ ] Simplifier le design et le code
- [ ] Limiter les scripts inutiles

---

# 🎨 Partie 1: Prototypage Figma

## Figma Design Link
**Dashboard Landing Page**: [https://www.figma.com/design/khmdYY3XhwG7YkHnzHIz4y/Design?node-id=0-1&t=s235pn52J2pxEhqz-1](https://www.figma.com/design/khmdYY3XhwG7YkHnzHIz4y/Design?node-id=0-1&t=s235pn52J2pxEhqz-1)

## Éléments essentiels d'une landing page

### 1. Header
- Logo de l'entreprise
- Navigation principale
- CTA (Call-to-Action) principal
- Menu mobile responsive

### 2. Hero Section
- Titre accrocheur
- Sous-titre explicatif
- Image/vidéo illustrative
- Bouton d'action principal

### 3. Section Fonctionnalités
- 3-4 fonctionnalités clés
- Icônes et descriptions
- Mise en avant des bénéfices

### 4. Section À propos
- Histoire de l'entreprise
- Mission et vision
- Équipe ou fondateurs

### 5. Section Témoignages
- Avis clients
- Logos partenaires
- Statistiques de performance

### 6. Section Contact/Newsletter
- Formulaire de contact
- Inscription newsletter
- Informations de contact

### 7. Footer
- Liens utiles
- Réseaux sociaux
- Mentions légales

## Principes de design

### UX/UI
- **Clarté** : Message clair et compréhensible
- **Simplicité** : Design épuré et focalisé
- **Cohérence** : Identité visuelle uniforme
- **Accessibilité** : Respect des standards WCAG

### Responsive Design
- **Mobile First** : Design adapté mobile
- **Breakpoints** : 320px, 768px, 1024px, 1440px
- **Touch-friendly** : Boutons et liens adaptés

### Performance
- **Images optimisées** : Formats WebP, compression
- **Chargement rapide** : < 3 secondes
- **SEO friendly** : Structure sémantique

---

# 🌱 Partie 2: Éco-conception

## Objectif
Reprendre votre landing page et l'adapter pour respecter les principes d'éco-conception (design minimaliste, images compressées, contenu essentiel).

## Principes d'éco-conception web

### 1. Optimisation des médias
- **Images** :
  - Compression WebP/AVIF
  - Redimensionnement approprié
  - Lazy loading
  - Formats adaptés (SVG pour icônes)
- **Vidéos** :
  - Compression optimale
  - Streaming adaptatif
  - Autoplay désactivé par défaut

### 2. Code optimisé
- **CSS** :
  - Minification
  - Suppression du code mort
  - CSS critique inline
  - Préfixes navigateurs optimisés
- **JavaScript** :
  - Bundling et minification
  - Tree shaking
  - Code splitting
  - Suppression des dépendances inutiles

### 3. Performance
- **Chargement** :
  - CDN pour les ressources statiques
  - Compression Gzip/Brotli
  - Cache optimisé
  - HTTP/2 ou HTTP/3
- **Rendu** :
  - CSS critique
  - JavaScript asynchrone
  - Préchargement des ressources

### 4. Design minimaliste
- **Contenu** :
  - Texte essentiel uniquement
  - Suppression des éléments décoratifs
  - Hiérarchie visuelle claire
- **Couleurs** :
  - Palette limitée
  - Contraste optimisé
  - Mode sombre optionnel

## Métriques d'éco-conception

### Performance Web
- **Core Web Vitals** :
  - LCP (Largest Contentful Paint) < 2.5s
  - FID (First Input Delay) < 100ms
  - CLS (Cumulative Layout Shift) < 0.1
- **Lighthouse Score** : > 90/100
- **PageSpeed Insights** : > 90/100

### Impact environnemental
- **Carbon Footprint** :
  - < 1g CO2 par page vue
  - Mesure via Website Carbon Calculator
- **Energy Consumption** :
  - Optimisation CPU/GPU
  - Réduction des animations complexes
- **Data Transfer** :
  - < 1MB par page
  - Compression optimale

## Outils d'analyse
- **Lighthouse** : Audit de performance
- **PageSpeed Insights** : Analyse Google
- **GTmetrix** : Métriques détaillées
- **Website Carbon Calculator** : Impact CO2
- **Green Web Foundation** : Hébergement vert

## Bonnes pratiques
- **Mobile First** : Design responsive optimisé
- **Progressive Enhancement** : Fonctionnalités progressives
- **Accessibility** : Standards WCAG 2.1
- **SEO** : Optimisation moteurs de recherche
- **Security** : HTTPS, CSP, headers sécurisés

---

# 📋 Workflow Complet

## Étape 1: Prototypage (Figma)
1. **Créer le design** sur Figma
2. **Définir les composants** réutilisables
3. **Créer les variantes** mobile/desktop
4. **Ajouter les interactions** (prototype)
5. **Tester l'expérience** utilisateur

## Étape 2: Éco-conception
1. **Analyser le design** existant
2. **Identifier les optimisations** possibles
3. **Compresser les images** (WebP, AVIF)
4. **Simplifier le code** (CSS/JS minifié)
5. **Mesurer les performances** (Lighthouse)

## Étape 3: Validation
1. **Tester sur mobile** et desktop
2. **Vérifier l'accessibilité** (WCAG)
3. **Mesurer l'impact** environnemental
4. **Optimiser** selon les résultats
5. **Documenter** les améliorations

---

# 🎯 Résultats Attendus

## Prototypage
- ✅ Design Figma complet et interactif
- ✅ Responsive design (mobile + desktop)
- ✅ Composants réutilisables
- ✅ Prototype fonctionnel

## Éco-conception
- ✅ Lighthouse Score > 90/100
- ✅ Temps de chargement < 3 secondes
- ✅ Impact CO2 < 1g par page vue
- ✅ Images optimisées (WebP/AVIF)
- ✅ Code minifié et optimisé

## Documentation
- ✅ Screenshots avant/après optimisation
- ✅ Métriques de performance
- ✅ Rapport d'impact environnemental
- ✅ Guide d'optimisation
