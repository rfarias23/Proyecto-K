# 📊 PRODUCT REQUIREMENTS DOCUMENT

## Sistema de Predicción para Ruleta Europea
### Codename: MAYOR

**Versión:** 1.0  
**Fecha:** Febrero 2026  
**Estado:** En Desarrollo

---

## 📑 Tabla de Contenidos

1. [Resumen Ejecutivo](#1-resumen-ejecutivo)
2. [Visión del Producto](#2-visión-del-producto)
3. [Arquitectura Técnica](#3-arquitectura-técnica)
4. [Módulos del Sistema](#4-módulos-del-sistema)
5. [Modelo de Datos](#5-modelo-de-datos)
6. [Análisis de Riesgos y Recomendaciones](#6-análisis-de-riesgos-y-recomendaciones)
7. [Roadmap Técnico](#7-roadmap-técnico)
8. [Métricas de Éxito](#8-métricas-de-éxito)
9. [Apéndices](#9-apéndices)

---

## 1. Resumen Ejecutivo

### 1.1 Descripción General

**MAYOR** es un sistema de análisis y predicción para ruleta europea que combina **análisis estadístico basado en patrones históricos** con un **sistema heurístico de agrupaciones numéricas** (denominado "sistema energético"). El producto está desarrollado en Python con interfaz web Dash y persistencia en MySQL.

### 1.2 Stack Tecnológico

| Componente | Tecnología |
|------------|------------|
| **Frontend** | Dash (Plotly) - Puerto 8050/8053 |
| **Backend** | Python 3.x + mysql-connector |
| **Base de Datos** | MySQL (database: mayor) |
| **Librerías Core** | dash, plotly, pandas, numpy, itertools |

### 1.3 Características Principales

- ✅ Predicción dual: estadística + energética
- ✅ Detección de progresiones (aritméticas, geométricas, modulares)
- ✅ Dashboard interactivo con feedback sonoro
- ✅ Historial persistente con ventana deslizante
- ✅ Sistema de reflejos basado en geometría de la rueda

---

## 2. Visión del Producto

### 2.1 Problema que Resuelve

El sistema busca identificar patrones en secuencias históricas de números de ruleta para generar predicciones sobre posibles resultados futuros, combinando:

1. **Pattern matching estadístico:** Búsqueda de secuencias similares en historial
2. **Sistema energético:** Agrupaciones numéricas propietarias con lógica de activación
3. **Detección de progresiones:** Aritméticas, geométricas y modulares en las jugadas

### 2.2 Usuarios Objetivo

- Analistas de patrones numéricos
- Investigadores de sistemas probabilísticos
- Entusiastas de la estadística aplicada

### 2.3 Propuesta de Valor

| Para | Que necesitan | El producto ofrece |
|------|---------------|-------------------|
| Analistas | Visualizar patrones | Dashboard en tiempo real |
| Investigadores | Validar hipótesis | Historial y métricas |
| Entusiastas | Explorar sistemas | Múltiples algoritmos de predicción |

---

## 3. Arquitectura Técnica

### 3.1 Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────────────┐
│                    CAPA DE PRESENTACIÓN                          │
│   app.py (8050)  ←──→  app_a.py / observaciones.py (8053)       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      CAPA DE LÓGICA                              │
│  ┌────────────────┐  ┌──────────────┐  ┌─────────────────┐      │
│  │ModuloPrediccion│  │   logic.py   │  │  dao_historial  │      │
│  │ (ML+Energía)   │  │(Progresiones)│  │    (CRUD BD)    │      │
│  └────────────────┘  └──────────────┘  └─────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      CAPA DE DATOS                               │
│              MySQL (database: mayor)                             │
│     historial │ predicciones │ observaciones_test                │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Flujo de Datos

```mermaid
sequenceDiagram
    participant U as Usuario
    participant D as Dashboard
    participant M as ModuloPrediccion
    participant DB as MySQL

    U->>D: Ingresa número ganador
    D->>DB: INSERT historial (ventana deslizante)
    D->>M: predecir(jugada)
    M->>DB: SELECT patrones similares
    M->>M: Calcular predicción energética
    M-->>D: {estadística, energética}
    D-->>U: Visualización + sonido si acierto
```

### 3.3 Flujo Detallado

1. **Entrada de número ganador** → Actualización de historial (ventana deslizante pos0-pos4)
2. **Trigger de predicción** → `ModuloPrediccion.predecir(jugada)`
3. **Generación dual** → Predicción estadística (SQL) + Predicción energética (heurística)
4. **Detección de progresiones** → `logic.py` analiza patrones aritméticos/geométricos
5. **Presentación** → Dashboard Dash con feedback sonoro en aciertos

---

## 4. Módulos del Sistema

### 4.1 ModuloPrediccion (`modulo_prediccion.py`)

#### 4.1.1 Predicción Estadística (SQL-based)

**Método:** Pattern matching con tolerancia sobre historial

```sql
SELECT pos0 FROM historial
WHERE pos4 = %s
  AND pos1 IN (pos0, pos1, pos2)
  AND pos2 IN (pos0, pos1, pos2)
  AND pos3 IN (pos0, pos1, pos2)
```

**Output:** Frecuencias de números ganadores en patrones similares, ordenados por ocurrencia

#### 4.1.2 Sistema Energético (Heurístico)

Agrupación propietaria de los 36 números en 9 "grupos energéticos":

| Grupo | Números |
|-------|---------|
| 5 | 26, 32, 5, 10 |
| 3 | 3, 15, 24, 23 |
| 8 | 35, 19, 16, 8 |
| 4 | 12, 4, 33, 30 |
| 1 | 28, 21, 1, 11 |
| 2 | 7, 2, 20, 36 |
| 13 | 29, 25, 14, 13 |
| 17 | 18, 17, 31, 27 |
| 6 | 22, 34, 9, 6 |

**Lógica de activación:**
- Si 2+ números de la jugada pertenecen al mismo grupo → **grupo activado**
- Predicción = números del grupo activado + reflejos del último número

```python
def grupos_activados(jugada):
    conteo = {}
    for n in jugada:
        if n == 0:
            continue
        g = grupo_energetico(n)
        conteo[g] = conteo.get(g, 0) + 1
    return [g for g, c in conteo.items() if c >= 2]
```

#### 4.1.3 Sistema de Reflejos

Simetrías calculadas sobre la posición física en la rueda:

```python
def reflejos(n):
    idx = INDICE[n]
    resultados = set()
    
    # Espejo hemisferio 1-18
    if 1 <= idx <= 18:
        r19 = 19 - idx
        if 1 <= r19 <= 36:
            resultados.add(RUEDA[r19])
    
    # Espejo hemisferio 19-36
    if 19 <= idx <= 36:
        r55 = 55 - idx
        if 1 <= r55 <= 36:
            resultados.add(RUEDA[r55])
    
    # Espejo total (complemento)
    r37 = 37 - idx
    if 1 <= r37 <= 36:
        resultados.add(RUEDA[r37])
    
    return resultados
```

### 4.2 Detección de Progresiones (`logic.py`)

| Tipo | Definición | Ejemplo |
|------|------------|---------|
| **Aritmética** | Tríos con diferencia constante ≤6 | 5-8-11 (dif=3) |
| **Geométrica** | Razón constante entre consecutivos | 2-6-18 (razón=3) |
| **Modular** | Diferencia constante mod 37 | 5-15-25 (dif=10 mod 37) |
| **Pares** | Números con diferencias 1, 2, 3 o 4 | dif1: 7-8, dif2: 10-12 |

```python
def detectar_progresiones(nums, limite=50):
    progresiones = []
    
    # Progresiones aritméticas de 3
    for comb in itertools.combinations(nums, 3):
        a, b, c = sorted(comb)
        if (b - a) == (c - b) and (b - a) <= 6:
            progresiones.append((a, b, c))
    
    # Progresión geométrica
    razones = [nums[i] / nums[i-1] for i in range(1, len(nums)) if nums[i-1] != 0]
    if razones and all(r == razones[0] for r in razones):
        geom = f"Geométrica con razón {razones[0]}"
    
    # Progresión modular
    modulo = 37
    difs_mod = [(nums[i] - nums[i-1]) % modulo for i in range(1, len(nums))]
    if difs_mod and all(d == difs_mod[0] for d in difs_mod):
        mod = f"Modular con diferencia {difs_mod[0]} (mod {modulo})"
    
    return progresiones, geom, mod
```

### 4.3 DAO Historial (`dao_historial.py`)

| Método | Descripción |
|--------|-------------|
| `ultimos_n(n)` | Devuelve las últimas n jugadas |
| `ultima()` | Devuelve la última jugada |
| `insert_desde_jugada(nuevo, actual)` | Inserta con ventana deslizante |
| `buscar_equivalentes(patron4)` | Busca patrones similares en historial |

### 4.4 Estado en Memoria (`estado_ruleta.py`)

```python
historial_giros = []  # Máximo 5 elementos

def registrar_giro(numero):
    historial_giros.append(numero)
    if len(historial_giros) > 5:
        historial_giros.pop(0)

def obtener_ultimos_5():
    return historial_giros.copy()
```

---

## 5. Modelo de Datos

### 5.1 Diagrama ER

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────────┐
│    historial    │       │  predicciones   │       │  observaciones_test │
├─────────────────┤       ├─────────────────┤       ├─────────────────────┤
│ id (PK)         │       │ id (PK)         │       │ id (PK)             │
│ pos0            │◄──────│ jugada_id (FK)  │       │ jugada_id (FK)      │
│ pos1            │       │ jugada_usuario  │       │ numeros_jugada      │
│ pos2            │       │ total_equiv     │       │ dif1, dif2, dif3    │
│ pos3            │       │ predicciones    │       │ dif4                │
│ pos4            │       │ top9            │       │ progresiones        │
│ fecha           │       │ numero_probable │       │ geom_progresiones   │
└─────────────────┘       │ freq_maxima     │       │ mod_progresiones    │
                          │ fecha           │       │ ampliaciones        │
                          └─────────────────┘       └─────────────────────┘
```

### 5.2 Tabla: `historial`

Almacena secuencias de números con ventana deslizante de 5 posiciones.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INT PK | Identificador único auto-incremental |
| `pos0` | INT | Número ganador (más reciente) |
| `pos1` | INT | Número anterior a pos0 |
| `pos2` | INT | Número anterior a pos1 |
| `pos3` | INT | Número anterior a pos2 |
| `pos4` | INT | Número más antiguo de la ventana |
| `fecha` | DATETIME | Timestamp de registro |

**Índices recomendados:**
```sql
CREATE INDEX idx_patron ON historial(pos1, pos2, pos3, pos4);
CREATE INDEX idx_fecha ON historial(fecha DESC);
```

### 5.3 Tabla: `predicciones`

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INT PK | Identificador único |
| `fecha` | DATETIME | Timestamp de predicción |
| `jugada_usuario` | JSON | Array de 4 números de entrada |
| `total_equivalentes` | INT | Patrones similares encontrados |
| `predicciones` | JSON | Lista completa con frecuencias |
| `top9` | JSON | Top 9 predicciones |
| `numero_mas_probable` | INT | Top 1 por frecuencia |
| `frecuencia_maxima` | INT | Ocurrencias del top 1 |

### 5.4 Tabla: `observaciones_test`

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INT PK | Identificador único |
| `jugada_id` | INT FK | Referencia a historial |
| `numeros_jugada` | VARCHAR | Números separados por coma |
| `dif1` | TEXT | Pares con diferencia 1 |
| `dif2` | TEXT | Pares con diferencia 2 |
| `dif3` | TEXT | Pares con diferencia 3 |
| `dif4` | TEXT | Pares con diferencia 4 |
| `progresiones` | TEXT | Progresiones aritméticas detectadas |
| `geom_progresiones` | TEXT | Progresiones geométricas |
| `mod_progresiones` | TEXT | Progresiones modulares |
| `ampliaciones` | TEXT | Campo editable para notas |

---

## 6. Análisis de Riesgos y Recomendaciones

> ⚠️ **NOTA IMPORTANTE:** Esta sección contiene evaluación crítica desde perspectiva de Data Science con recomendaciones accionables.

### 6.1 Matriz de Riesgos Técnicos

| Riesgo | Severidad | Estado | Mitigación Propuesta |
|--------|-----------|--------|---------------------|
| Ausencia de backtesting | 🔴 **CRÍTICO** | ❌ No implementado | Implementar walk-forward validation |
| Overfitting en query SQL | 🔴 **ALTO** | ⚠️ Parcial | Añadir mínimo de matches requerido |
| Data leakage potencial | 🟡 **MEDIO** | ⚠️ Por revisar | Revisar inclusión de pos0 en búsqueda |
| Sistema energético no validado | 🟡 **MEDIO** | ❓ Sin datos | Documentar fundamento y medir hit rate |
| Sin métricas de performance | 🔴 **CRÍTICO** | ❌ No implementado | Implementar tracking de accuracy y ROI |

### 6.2 Recomendaciones Técnicas Detalladas

---

#### 📋 REC-001: Implementar Framework de Backtesting

**Prioridad:** 🔴 CRÍTICA  
**Esfuerzo:** 3-5 días  
**Impacto:** Alto

**Problema:**
No existe validación histórica del modelo. Sin backtesting, es imposible saber si las predicciones tienen valor predictivo real o son ruido estadístico.

**Implementación sugerida:**

```python
from sklearn.model_selection import TimeSeriesSplit
from collections import defaultdict

class BacktestEngine:
    def __init__(self, historial, modulo_prediccion):
        self.historial = historial
        self.predictor = modulo_prediccion
        self.resultados = defaultdict(list)
    
    def run_backtest(self, window=100, top_n=9):
        """
        Walk-forward validation: simula predicciones en tiempo real
        usando solo datos disponibles hasta cada momento.
        """
        aciertos = {1: 0, 3: 0, 9: 0}
        total = 0
        
        for i in range(window, len(self.historial)):
            # Datos disponibles hasta el momento i-1
            jugada = [
                self.historial[i-1]['pos0'],
                self.historial[i-2]['pos0'],
                self.historial[i-3]['pos0'],
                self.historial[i-4]['pos0']
            ]
            
            # Predicción
            pred = self.predictor.predecir(jugada)
            predichos = [p[0] for p in pred['predicciones'][:top_n]]
            
            # Resultado real
            real = self.historial[i]['pos0']
            
            # Evaluar
            if predichos and real == predichos[0]:
                aciertos[1] += 1
            if real in predichos[:3]:
                aciertos[3] += 1
            if real in predichos[:9]:
                aciertos[9] += 1
            
            total += 1
            
            self.resultados['predicciones'].append({
                'jugada': jugada,
                'predichos': predichos,
                'real': real,
                'acierto': real in predichos
            })
        
        return {
            'hit_rate_1': aciertos[1] / total,
            'hit_rate_3': aciertos[3] / total,
            'hit_rate_9': aciertos[9] / total,
            'total_evaluados': total,
            'baseline_random_9': 9/37  # 24.3%
        }
```

**Criterio de éxito:** Hit Rate @ 9 > 24.3% (baseline aleatorio)

---

#### 📋 REC-002: Añadir Métricas de Performance en Tiempo Real

**Prioridad:** 🟠 ALTA  
**Esfuerzo:** 2-3 días  
**Impacto:** Alto

**Métricas a trackear:**

| Métrica | Fórmula | Interpretación |
|---------|---------|----------------|
| **Hit Rate @ N** | aciertos_en_top_N / total | % ganador en top N predicciones |
| **Expected Value** | (hit_rate × 35) - (1 - hit_rate) | ROI simulado con payout 35:1 |
| **Lift vs Random** | hit_rate / (N/37) | Mejora sobre azar |
| **Confianza** | matches_encontrados | Robustez de la predicción |

**Implementación sugerida:**

```python
class MetricsTracker:
    def __init__(self):
        self.predictions = []
        self.results = []
    
    def log_prediction(self, jugada, prediccion, timestamp):
        self.predictions.append({
            'timestamp': timestamp,
            'jugada': jugada,
            'top9': prediccion['predicciones'][:9],
            'energetica': prediccion['prediccion_energetica'],
            'confianza': prediccion['total_equivalentes']
        })
    
    def log_result(self, numero_real, prediction_id):
        pred = self.predictions[prediction_id]
        top9_nums = [p[0] for p in pred['top9']]
        
        self.results.append({
            'prediction_id': prediction_id,
            'real': numero_real,
            'hit_1': numero_real == top9_nums[0] if top9_nums else False,
            'hit_3': numero_real in top9_nums[:3],
            'hit_9': numero_real in top9_nums,
            'hit_energetica': numero_real in pred['energetica']
        })
    
    def get_dashboard_metrics(self, last_n=100):
        recent = self.results[-last_n:]
        return {
            'hit_rate_1': sum(r['hit_1'] for r in recent) / len(recent),
            'hit_rate_9': sum(r['hit_9'] for r in recent) / len(recent),
            'hit_rate_energetica': sum(r['hit_energetica'] for r in recent) / len(recent),
            'expected_value': self._calculate_ev(recent),
            'total_tracked': len(self.results)
        }
    
    def _calculate_ev(self, results):
        # Asumiendo apuesta a top 9 números
        wins = sum(r['hit_9'] for r in results)
        losses = len(results) - wins
        # Payout 35:1, pero apostamos a 9 números
        return (wins * 35 - losses * 9) / len(results)
```

**Nueva tabla SQL:**

```sql
CREATE TABLE metricas_tracking (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATETIME,
    prediction_id INT,
    numero_real INT,
    hit_1 BOOLEAN,
    hit_3 BOOLEAN,
    hit_9 BOOLEAN,
    hit_energetica BOOLEAN,
    confianza INT,
    FOREIGN KEY (prediction_id) REFERENCES predicciones(id)
);
```

---

#### 📋 REC-003: Refactorizar Query SQL para Evitar Overfitting

**Prioridad:** 🟠 ALTA  
**Esfuerzo:** 1 día  
**Impacto:** Medio

**Problema actual:**
El query con múltiples `IN()` puede encontrar "patrones" espurios con muy pocos matches, generando predicciones sin significancia estadística.

**Query actual (problemático):**
```sql
SELECT pos0 FROM historial
WHERE pos4 = %s
  AND pos1 IN (%s, %s, %s)
  AND pos2 IN (%s, %s, %s)
  AND pos3 IN (%s, %s, %s)
```

**Solución:**

```python
MIN_MATCHES = 5  # Threshold configurable

def predecir_robusto(self, jugada):
    resultado = self.predecir(jugada)
    
    if resultado['total_equivalentes'] < MIN_MATCHES:
        return {
            'predicciones': [],
            'total_equivalentes': resultado['total_equivalentes'],
            'confianza': 'BAJA',
            'mensaje': f'Solo {resultado["total_equivalentes"]} matches. Mínimo requerido: {MIN_MATCHES}',
            'prediccion_energetica': resultado['prediccion_energetica']  # Fallback
        }
    
    # Añadir score de confianza
    resultado['confianza'] = self._calcular_confianza(resultado)
    return resultado

def _calcular_confianza(self, resultado):
    matches = resultado['total_equivalentes']
    if matches >= 20:
        return 'ALTA'
    elif matches >= 10:
        return 'MEDIA'
    elif matches >= MIN_MATCHES:
        return 'BAJA'
    return 'INSUFICIENTE'
```

---

#### 📋 REC-004: Documentar y Validar Sistema Energético

**Prioridad:** 🟡 MEDIA  
**Esfuerzo:** 2-3 días  
**Impacto:** Medio

**Acciones requeridas:**

1. **Documentar fundamento teórico:**
   - ¿Cuál es el origen de los 9 grupos?
   - ¿Basado en posición física, numerología, análisis estadístico?
   - ¿Existe literatura o investigación previa?

2. **Medir hit rate específico:**

```python
def evaluar_sistema_energetico(historial, window=500):
    aciertos = 0
    total = 0
    
    for i in range(5, len(historial)):
        jugada = [historial[j]['pos0'] for j in range(i-4, i)]
        prediccion = prediccion_visual(jugada)
        real = historial[i]['pos0']
        
        if real in prediccion:
            aciertos += 1
        total += 1
    
    return {
        'hit_rate': aciertos / total,
        'baseline': len(prediccion) / 37,  # Comparar con random
        'lift': (aciertos / total) / (len(prediccion) / 37)
    }
```

3. **A/B Test:**

| Variante | Descripción | Métrica |
|----------|-------------|---------|
| A | Solo estadístico | Hit Rate @ 9 |
| B | Solo energético | Hit Rate @ 9 |
| C | Combinado (actual) | Hit Rate @ 9 |

---

#### 📋 REC-005: Añadir Disclaimer Legal y Educativo

**Prioridad:** 🟠 ALTA  
**Esfuerzo:** 0.5 días  
**Impacto:** Legal/Reputacional

**Implementación en UI:**

```python
# En layout/estructura.py

disclaimer = html.Div([
    html.H4("⚠️ Aviso Importante", style={'color': '#c62828'}),
    html.P([
        "Este sistema es una ",
        html.Strong("herramienta de análisis estadístico con fines educativos"),
        ". La ruleta es un juego de azar donde ",
        html.Strong("cada giro es matemáticamente independiente"),
        ". Ningún sistema puede garantizar ganancias. ",
        "La expectativa matemática siempre favorece a la casa (-2.7%). ",
        html.Strong("Juega responsablemente.")
    ], style={'fontSize': '12px', 'color': '#666'})
], style={
    'backgroundColor': '#fff3e0',
    'padding': '10px',
    'borderRadius': '5px',
    'marginBottom': '20px',
    'border': '1px solid #ffcc80'
})
```

---

### 6.3 Contexto Matemático (Disclosure)

> ⚠️ **IMPORTANTE:** Desde una perspectiva estrictamente matemática:

| Aspecto | Realidad |
|---------|----------|
| **Expectativa** | -2.7% (ventaja de la casa por el 0) |
| **Memoria** | CERO - cada giro es estadísticamente independiente |
| **Patrones históricos** | No tienen poder predictivo teórico en un sistema verdaderamente aleatorio |

**Sin embargo, el sistema tiene valor como:**

- ✅ Herramienta de análisis y visualización de datos
- ✅ Plataforma de investigación de patrones numéricos
- ✅ Proyecto educativo sobre estadística y probabilidad
- ✅ Framework para experimentar con algoritmos de predicción

---

## 7. Roadmap Técnico

### 7.1 Fase 1: Fundamentos (Sprint 1-2)

| # | Tarea | Esfuerzo | Prioridad | Estado |
|---|-------|----------|-----------|--------|
| 1.1 | Implementar framework de backtesting | 5 días | P0 | 🔴 Pendiente |
| 1.2 | Dashboard de métricas (hit rate, ROI simulado) | 3 días | P0 | 🔴 Pendiente |
| 1.3 | Añadir disclaimer legal en UI | 0.5 días | P0 | 🔴 Pendiente |
| 1.4 | Refactorizar query con MIN_MATCHES threshold | 1 día | P1 | 🔴 Pendiente |
| 1.5 | Tests unitarios para módulos core | 2 días | P1 | 🔴 Pendiente |

**Entregable:** Sistema con validación básica y métricas visibles

### 7.2 Fase 2: Validación (Sprint 3-4)

| # | Tarea | Esfuerzo | Prioridad | Estado |
|---|-------|----------|-----------|--------|
| 2.1 | A/B test: energético vs estadístico vs combinado | 5 días | P1 | 🔴 Pendiente |
| 2.2 | Documentar fundamento teórico de grupos energéticos | 2 días | P1 | 🔴 Pendiente |
| 2.3 | Comparación estadística vs baseline aleatorio | 2 días | P1 | 🔴 Pendiente |
| 2.4 | Análisis de sensibilidad de parámetros | 3 días | P2 | 🔴 Pendiente |

**Entregable:** Reporte de validación con conclusiones sobre eficacia

### 7.3 Fase 3: Optimización (Sprint 5+)

| # | Tarea | Esfuerzo | Prioridad | Estado |
|---|-------|----------|-----------|--------|
| 3.1 | Machine Learning: entrenar modelo supervisado | 10 días | P2 | 🔴 Pendiente |
| 3.2 | Feature engineering: variables derivadas | 5 días | P2 | 🔴 Pendiente |
| 3.3 | API REST para integración externa | 5 días | P3 | 🔴 Pendiente |
| 3.4 | Exportación de datos y reportes | 3 días | P3 | 🔴 Pendiente |

**Entregable:** Sistema optimizado con capacidades avanzadas

### 7.4 Diagrama de Gantt

```
Semana:     1    2    3    4    5    6    7    8
           ─────────────────────────────────────────
Fase 1:    ████████████████
  1.1      ██████████
  1.2           ██████
  1.3               ██
  1.4                ███
           ─────────────────────────────────────────
Fase 2:                   ████████████████
  2.1                     ██████████
  2.2                          ████
  2.3                              ████
           ─────────────────────────────────────────
Fase 3:                                   ████████→
  3.1                                     ██████████→
```

---

## 8. Métricas de Éxito

### 8.1 KPIs Técnicos

| Métrica | Target | Método de Medición | Frecuencia |
|---------|--------|-------------------|------------|
| Hit Rate @ 9 | > 24.3% | Superar baseline aleatorio (9/37) | Diario |
| Hit Rate @ 1 | > 2.7% | Superar probabilidad uniforme (1/37) | Diario |
| Cobertura backtesting | > 1,000 jugadas | Muestra estadísticamente significativa | Setup |
| Latencia predicción | < 500ms | Tiempo input → visualización | Por request |
| Disponibilidad | > 99% | Uptime monitoring | Mensual |

### 8.2 KPIs de Producto

| Métrica | Target | Notas |
|---------|--------|-------|
| Registros en historial | > 10,000 | Base mínima para análisis significativo |
| Documentación completa | 100% | Todos los módulos documentados |
| Cobertura de tests | > 80% | Módulos core |
| Bugs críticos abiertos | 0 | Sin errores bloqueantes |

### 8.3 Criterios de Validación

```python
def validar_sistema(metricas):
    """
    Criterios para considerar el sistema validado
    """
    checks = {
        'hit_rate_supera_baseline': metricas['hit_rate_9'] > 0.243,
        'muestra_significativa': metricas['total_evaluados'] >= 1000,
        'confianza_estadistica': metricas['p_value'] < 0.05,
        'sin_data_leakage': metricas['leakage_check'] == 'PASS'
    }
    
    return all(checks.values()), checks
```

---

## 9. Apéndices

### 9.1 Estructura de Archivos

```
proyecto/
├── app.py                 # Aplicación principal Dash (puerto 8050)
├── app_a.py               # Aplicación secundaria observaciones
├── config.json            # Configuración de BD y refresh
├── db.py                  # Conexión MySQL
├── dao_historial.py       # CRUD para tabla historial
├── logic.py               # Detección de progresiones
├── modulo_prediccion.py   # Motor de predicción dual
├── observaciones.py       # Gestión de observaciones
├── estado_ruleta.py       # Estado en memoria (últimos 5)
├── requirements.txt       # Dependencias Python
│
├── layout/
│   └── estructura.py      # Layout principal Dash
│
├── callbacks/
│   ├── jugada.py          # Callbacks de jugada
│   └── mesa.py            # Callbacks de mesa
│
├── tests/                 # [PENDIENTE]
│   ├── test_prediccion.py
│   ├── test_logic.py
│   └── test_backtest.py
│
└── docs/
    └── PRD.md             # Este documento
```

### 9.2 Mapeo Rueda Europea

Secuencia física de la rueda (índice 0-36):

```python
RUEDA = [
    0,                                          # Índice 0
    32, 15, 19, 4, 21, 2, 25, 17, 34, 6,       # Índices 1-10
    27, 13, 36, 11, 30, 8, 23, 10, 5, 24,      # Índices 11-20
    16, 33, 1, 20, 14, 31, 9, 22, 18, 29,      # Índices 21-30
    7, 28, 12, 35, 3, 26                        # Índices 31-36
]

# Diccionario número → índice
INDICE = {num: i for i, num in enumerate(RUEDA)}
# Ejemplo: INDICE[32] = 1, INDICE[26] = 36
```

### 9.3 Configuración (`config.json`)

```json
{
  "host": "localhost",
  "user": "root",
  "password": "admin",
  "database": "mayor",
  "refresh_interval": 5000
}
```

### 9.4 Dependencias (`requirements.txt`)

```
dash==2.15.0
plotly==5.18.0
pandas==2.1.4
numpy==1.26.2
matplotlib
mysql-connector-python
kaleido
dash_table
pymysql
sqlalchemy
```

### 9.5 Glosario

| Término | Definición |
|---------|------------|
| **Hit Rate @ N** | Porcentaje de veces que el número ganador está entre las top N predicciones |
| **Grupo Energético** | Agrupación propietaria de 4 números con comportamiento teóricamente correlacionado |
| **Reflejo** | Número simétrico en la rueda física según diferentes ejes de simetría |
| **Ventana deslizante** | Últimos 5 números (pos0-pos4) que se desplazan con cada nuevo giro |
| **Pattern matching** | Búsqueda de secuencias históricas similares a la jugada actual |
| **Backtesting** | Validación del modelo usando datos históricos simulando predicciones en tiempo real |
| **Walk-forward** | Método de backtesting que simula condiciones reales sin look-ahead bias |
| **Baseline** | Referencia de comparación (ej: probabilidad aleatoria) |
| **Lift** | Mejora porcentual sobre el baseline |
| **Data leakage** | Uso accidental de información futura en entrenamiento/predicción |

---

## 📝 Historial de Cambios

| Versión | Fecha | Autor | Cambios |
|---------|-------|-------|---------|
| 1.0 | Feb 2026 | - | Versión inicial del PRD |

---

## 📧 Contacto

Para preguntas sobre este documento o el proyecto, contactar al equipo de desarrollo.

---

*Documento generado: Febrero 2026 | Versión 1.0*
