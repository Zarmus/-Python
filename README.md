# AutoML Regression Pipeline

Автоматизированный конвейер для задач **множественной регрессии**, который выполняет полный цикл: от загрузки данных до выбора лучшей модели с визуализацией результатов.

## Возможности

- **Автоматический EDA** — анализ пропусков, статистика, корреляции
- **Умная предобработка** — адаптивная стратегия заполнения пропусков в зависимости от их доли и наличия выбросов
- **Кодирование категорий** — One-Hot Encoding (≤15 категорий) или Ordinal Encoding (>15)
- **Автовыбор скейлера** — StandardScaler или MinMaxScaler на основе асимметрии признаков
- **Подбор гиперпараметров** — RandomizedSearchCV с кросс-валидацией
- **Визуализация** — scatter-plot предсказаний и гистограмма ошибок

## Архитектура конвейера
load_data() → eda() → preprocess() → train_models() → select_model() → score()

## Установка

```bash
git clone https://github.com/Zarmus/-Python.git
cd -Python
pip install -r requirements.txt
```
## Быстрый старт
```python
from sklearn.datasets import fetch_california_housing
import pandas as pd

data = fetch_california_housing()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['MedHouseVal'] = data.target
df.to_csv('california_housing.csv', index=False)

model = AutoMLRegressor(random_state=42, test_size=0.2, n_iter=50, cv=5)
model.fit('california_housing.csv', target_column='MedHouseVal')
```
## Параметры
**random_state** = 42 - воспроизводимость.

**test_size** = 0.2 - доля тестовой выборки.

**n_iter** = 50 - количество итераций RandomizedSearchCV.

**cv** = 5 - количество фолдов кросс-валидации.
## Стратегия обработки пропусков
Если доля пропусков состовляет **больше 70%** - удаление столбца.

Если доля пропусков состаавляет **меньше 5%** - удаление строк.

Если доля пропусков состовляет **от 5 до 70 процентов включительно**, то заполняем медианой или средним для чисел, модой для категорий.
## Метрики
**RMSE** — среднеквадратичная ошибка.

**MAE** — средняя абсолютная ошибка.

**R²** — коэффициент детерминации.
## Визуализация
**prediction.png** — реальные vs предсказанные значения

**residuals.png** — распределение ошибок
## Модели
**LinearRegression**

**DecisionTreeRegressor**

---
Автор [Zarmus](https://github.com/Zarmus)