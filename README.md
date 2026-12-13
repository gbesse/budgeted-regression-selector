# budgeted-regression-selector

## Français

Choisir les tests sous budget avec couverture et obligations vérifiées.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m budgeted_regression_selector examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Choisit exactement un sous-ensemble de tests sous budget de durée, en imposant les tests obligatoires et en couvrant les caractéristiques modifiées pondérées sans compter deux fois les recouvrements. Renvoie aussi ce qui reste non couvert.

### Limites

20 tests maximum, durées et couvertures déclarées ; ne lance pas les tests et ne prouve pas leur efficacité sur de vrais défauts. Optimisation classique, pas supériorité SOTA.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Choose tests under budget with verified coverage and obligations.

Synthetic data; no network access or secret required.

```sh
python -m budgeted_regression_selector examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Exactly selects a test subset under runtime budget, enforcing mandatory tests and covering weighted changed features without double-counting overlap. Also returns uncovered features.

### Limits

At most 20 tests, declared runtimes and coverage; does not run tests or prove real defect detection. Classical optimization, not SOTA superiority.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Elegir pruebas bajo presupuesto con cobertura y obligaciones verificadas.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m budgeted_regression_selector examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Selecciona exactamente un subconjunto de pruebas bajo presupuesto temporal, impone obligatorias y cubre características modificadas ponderadas sin duplicar solapamientos. Devuelve características no cubiertas.

### Límites

Máximo 20 pruebas, tiempos y coberturas declarados; no ejecuta pruebas ni prueba detección real de fallos. Optimización clásica, no superioridad SOTA.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/gbesse/measureplan
- https://developers.google.com/optimization

## Dépendances / Dependencies / Dependencias

FR : contrairement à MeasurePlan, la sélection ferme transitivement les prérequis de tests (`requires`) et ne facture qu’une fois les initialisations partagées (`setups`, `setup_costs_ms`). Un prérequis obligatoire trop coûteux bloque la sélection, et les cycles sont refusés. Les durées représentent une exécution sérielle déclarée, sans estimation de parallélisme.

EN: unlike MeasurePlan, selection closes test prerequisites transitively (`requires`) and charges shared initialization only once (`setups`, `setup_costs_ms`). An over-budget mandatory prerequisite blocks selection; cycles are rejected. Durations represent declared serial execution without a parallelism estimate.

ES: a diferencia de MeasurePlan, la selección cierra transitivamente requisitos de pruebas (`requires`) y cobra inicialización compartida una vez (`setups`, `setup_costs_ms`). Requisito obligatorio demasiado costoso bloquea selección; rechaza ciclos. Duraciones representan ejecución serial declarada sin estimar paralelismo.


## Mise à jour / Update / Actualización

Le budget facultatif state_limit borne l’exploration et indique si l’optimalité a été vérifiée.

Allow a state limit and report whether optimality was verified.

Permitir un límite de estados e indicar si se verificó la optimalidad.
