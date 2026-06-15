import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import OrdinalEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import RandomizedSearchCV
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score

class AutoMLRegressor:
    def __init__(self, random_state=42, test_size=0.2, n_iter=50, cv=5):
        self.random_state = random_state #воспроизводимость случайных операций
        self.test_size = test_size #доля тестовой выборки
        self.n_iter = n_iter #количество итераций в RandomSearch
        self.cv = cv #кол-во фолдов кросс-валидации(на какое кол-во частей разбиваются данные)

        self.X = None  # все признаки (матрица признаков)
        self.y = None  # целевая переменная
        self.X_train = None #обучающие признаки
        self.X_test = None #тестовые признаки
        self.y_train = None #обучающие целевые переменные
        self.y_test = None #тестовые целевые переменные

        self.feature_names = None #список названий признаков
        self.target_name = None #название целевого столбца

        self.eda_res = {} #словарь для хранения статистики

        self.scaler = None #скейлер(MinMaxScaler или StandardScaler)
        self.encoders = {} #словарь енкодеров для категориальных столбцов
        self.categoric_columns = [] #список категориальных столбцов
        self.numeric_columns = [] #список числовых столбцов
        #Результаты обучения и выбора моедли
        self.models_res = [] #список результатов для каждой модели
        self.best_model = None #лучшая модель
        self.best_parameters = None #гиперпараметры модели
        self.best_rmse_cv = None #значение RMSE на кросс-валидации

        self.final_metrics = {} #финальные метрики на тестовой выборке

    def load_data(self, path, target_column):
        data = pd.read_csv(path) #читаем CSV-файл в DataFrame
        #пустой файл- ошибка
        if data.empty:
            raise ValueError(f"Файл пуст или не содержит данных")
        #если указанного целевого столбца нет в данных- ошибка
        if target_column not in data.columns:
            raise ValueError(f"Столбец '{target_column}' не найден в данных")

        self.target_name = target_column #сохранение имя целевой переменной
        #формируем список признаков(все столбцы, кроме целевого)
        self.feature_names = []
        for col in data.columns:
            if col != target_column:
                self.feature_names.append(col)
        if len(self.feature_names) == 0: #проверка, что признаки остались
            raise ValueError('После удаления целевой переменной не осталось признаков')

        self.X = data[self.feature_names]#сохранение матрицы признаков
        self.y = data[self.target_name]#сохранение вектора целевой переменной
    #основной метод запуска конвейера
    def fit(self, path, target_column):
        self.load_data(path, target_column) #загрузка данных
        self.eda() #проводим анализ данных
        self.preprocess() #предобработка данных(пропуски, кодирование и т.д.)
        self.train_models() #обучение и подбор гипер параметров для модели
        self.select_model() #выбор модели
        self.score() #вывод результата и оценка качества на тестовой выборке
        return self.best_model

    def eda(self):
        #определение числовых столбцов
        numeric_index = self.X.select_dtypes(include=['int64', 'float64']).columns
        self.numeric_columns = numeric_index.tolist()
    #если целевая переменная числовая - удаляем ее из списка числовых признаков
        if len(self.numeric_columns) > 0:
            if self.target_name in self.numeric_columns:
                self.numeric_columns.remove(self.target_name)
        #определение категориальных столбцов
        categoric_index = self.X.select_dtypes(include=['object', 'category']).columns
        self.categoric_columns = categoric_index.tolist()
        if (len(self.categoric_columns) > 0):
            if self.target_name in self.categoric_columns:
                self.categoric_columns.remove(self.target_name)
        #доля пропусков в признаках и целевой переменной в (%)
        dolX = (self.X.isnull().sum() / len(self.X)) * 100
        doly = (self.y.isnull().sum() / len(self.y)) * 100
        #сохранение в словаре eda_res
        self.eda_res['missing_values'] = {'X': dolX, 'y': doly}
        self.eda_res['numeric_stats'] = self.X[self.numeric_columns].describe()
        self.eda_res['categorical_stats'] = self.X[self.categoric_columns].nunique()
        #для каждого категориального столбца сохраняем лучшие частотные значения
        self.eda_res['categoric_info'] = {}
        for col in self.categoric_columns:
            self.eda_res['categoric_info'][col] = self.X[col].value_counts().head()
        #корреляционная матрица между числовыми признаками(взаимосвязь)
        self.eda_res['correlation_matrix'] = self.X[self.numeric_columns].corr()
    def preprocess(self):
        #разделение на обучающую и тестовую выборку
        X_train, X_test, y_train, y_test = train_test_split(self.X, self.y,
                                                            test_size=self.test_size,
                                                            random_state=self.random_state
                                                            )
        self.X_train = X_train
        self.X_test = X_test
        self.y_train = y_train
        self.y_test = y_test
        #обработка пропусков в числовых столбцах
        for col in self.numeric_columns:
            dolX = (self.X_train[col].isnull().sum() / len(self.X_train[col])) * 100
            if dolX > 70:
                #удаление столбца если пропусков больше 70%
                self.X_train = self.X_train.drop(columns=[col])
                self.X_test = self.X_test.drop(columns=[col])
                if col in self.numeric_columns:
                    self.numeric_columns.remove(col)
            elif dolX < 5:
                #удалем строки с пропусками если пропусков меньше 5%
                missing_rows = self.X_train[col].isnull()
                self.X_train = self.X_train.loc[~missing_rows]
                self.y_train = self.y_train.loc[~missing_rows]
                self.X_train = self.X_train.reset_index(drop=True)#сброс индексов после удаления строк
                self.y_train = self.y_train.reset_index(drop=True)
            else:#5 <= dolX <= 70
                #заполняем пропуски(медианой если выброс, иначе средним)
                q1 = self.X_train[col].quantile(0.25)
                q3 = self.X_train[col].quantile(0.75)
                IQR = q3 - q1
                bym = ((self.X_train[col] < (q1 - 1.5 * IQR)) | (self.X_train[col] > q3 + 1.5 * IQR)).any()
                if bym:
                    pull_value = self.X_train[col].median()
                    self.X_train[col] = self.X_train[col].fillna(pull_value)
                    self.X_test[col] = self.X_test[col].fillna(pull_value)
                else:
                    pull_value = self.X_train[col].mean()
                    self.X_train[col] = self.X_train[col].fillna(pull_value)
                    self.X_test[col] = self.X_test[col].fillna(pull_value)
        #обработка пропусков в категориальных столбцах
        for col in self.categoric_columns:
            dolX = (self.X_train[col].isnull().sum() / len(self.X_train[col])) * 100
            if dolX > 70:
                self.X_train = self.X_train.drop(columns=[col])
                self.X_test = self.X_test.drop(columns=[col])
                if col in self.categoric_columns:
                    self.categoric_columns.remove(col)
            elif dolX < 5:
                missing_rows = self.X_train[col].isnull()
                self.X_train = self.X_train.loc[~missing_rows]
                self.y_train = self.y_train.loc[~missing_rows]
                self.X_train = self.X_train.reset_index(drop=True)
                self.y_train = self.y_train.reset_index(drop=True)
            else: #5 <= dolX <= 70:
                #заполнение модой(частое значение)
                moda = self.X_train[col].mode()[0]
                self.X_train[col] = self.X_train[col].fillna(moda)
                self.X_test[col] = self.X_test[col].fillna(moda)
        #обновляем списки столбцов после обработки пропусков
        self.numeric_columns = self.X_train.select_dtypes(include=['int64', 'float64']).columns.tolist()
        self.categoric_columns = self.X_train.select_dtypes(include=['object', 'category']).columns.tolist()
        if self.target_name in self.numeric_columns:
            self.numeric_columns.remove(self.target_name)
        if self.target_name in self.categoric_columns:
            self.categoric_columns.remove(self.target_name)
        #кодирование категориальных признаков
        for col in self.categoric_columns.copy():#копия нужна для безопасной итерации
            unique_values = self.X_train[col].nunique()
            if unique_values <= 15:
                #OneHotEncoding
                encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
                #sparse_output(результат либо DataFrame либо разряженная матрица)
                #handle_unknown(если в тестовой выборке будет новая категория, то энкодер не будет выбрасывать ошибку из-за несовпадения)
                encond_data = encoder.fit_transform(self.X_train[[col]])#обучается и преобразует данные в матрицу(0/1)
                feature_names = encoder.get_feature_names_out([col])#генерация имен для новых столбцов
                encond_df = pd.DataFrame(encond_data, columns=feature_names, index=self.X_train.index)
                self.X_train = self.X_train.join(encond_df)#добавляем новые столбцы справа к сущ.(X_train)
                #используем обученный encoder, категории которые не встречались в обучение -> 0
                enconded_test = encoder.transform(self.X_test[[col]])
                enconded_testDF = pd.DataFrame(enconded_test, columns=feature_names, index=self.X_test.index)
                self.X_test = self.X_test.join(enconded_testDF)
                self.X_train = self.X_train.drop(columns=[col])
                self.X_test = self.X_test.drop(columns=[col])
                self.encoders[col] = encoder #сохранение в словарь
            else:
                #OrdinalEnconding
                #заменяет каждую категорию целым числом
                encoder = OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1)
                #handle_unknown='use_encoded_value' - присваивание новой категории значение unknown_value
                #unknown_value=-1 - незнакомые категори -> -1
                self.X_train[col] = encoder.fit_transform(self.X_train[[col]])
                # обучаем и сразу преобразуем в двумерный массив и присваиваем его обратно self.X_train[col]
                self.X_test[col] = encoder.transform(self.X_test[[col]])
                self.encoders[col] = encoder
        #обновляем списки столбцов после кодирования
        self.numeric_columns = self.X_train.select_dtypes(include=['int64', 'float64']).columns.tolist()
        self.categoric_columns = self.X_train.select_dtypes(include=['object', 'category']).columns.tolist()
        if self.target_name in self.numeric_columns:
            self.numeric_columns.remove(self.target_name)
        if self.target_name in self.categoric_columns:
            self.categoric_columns.remove(self.target_name)
        #масштабирование числовых признаков
        CoefAsim_list = []
        for colm in self.numeric_columns:
            CoefAsim_list.append(abs(self.X_train[colm].skew()))
        mean_asimCoef = np.mean(CoefAsim_list)
        if mean_asimCoef < 0.5:
            scaler = StandardScaler()
        else:
            scaler = MinMaxScaler()

        scaler.fit(self.X_train[self.numeric_columns])
        scaled_train = pd.DataFrame( #преоброзование в DataFrame для сохранения имен столбцов
            scaler.transform(self.X_train[self.numeric_columns]),
            columns=self.numeric_columns,
            index=self.X_train.index
        )
        self.X_train[self.numeric_columns] = scaled_train
        scaled_test = pd.DataFrame( #преоброзование в DataFrame для сохранения имен столбцов
            scaler.transform(self.X_test[self.numeric_columns]),
            columns=self.numeric_columns,
            index=self.X_test.index
        )
        self.X_test[self.numeric_columns] = scaled_test
        self.scaler = scaler
        # обновлением списков столбцов
        self.numeric_columns = self.X_train.select_dtypes(include=['int64', 'float64']).columns.tolist()
        self.categoric_columns = self.X_train.select_dtypes(include=['object', 'category']).columns.tolist()
        if self.target_name in self.numeric_columns:
            self.numeric_columns.remove(self.target_name)
        if self.target_name in self.categoric_columns:
            self.categoric_columns.remove(self.target_name)

    def train_models(self):
        if self.cv > len(self.X_train):#проверка, что cv не больше кол-во строк
            raise ValueError(f"cv={self.cv} больше количества строк в обучающей выборке ({len(self.X_train)})")
        #список моделей и их гиперпараметров
        models_param = [
            ('LinearRegression', LinearRegression(), {}),
            ('DecisionTreeRegressor', DecisionTreeRegressor(random_state=self.random_state), {'max_depth': [3, 5, 7, 10, None]})
            ]
        self.models_res = []
        for name, model, params in models_param:
        #RandomizedSearchCV- перебирает случайные комбинации гиперпараметров
            random_search = RandomizedSearchCV(
                estimator=model, param_distributions=params,
                n_iter=self.n_iter, cv=self.cv,
                random_state=self.random_state, scoring='neg_root_mean_squared_error',
                #neg_root_mean_squared_error - отрицательная метрика RMSE
                n_jobs=-1
            )
            random_search.fit(self.X_train, self.y_train)#обучение на тренировочных данных
            best_params = random_search.best_params_ #лучшие параметры
            best_rmse_cv = -random_search.best_score_ #лучшее значение RMSE(минус потому что scoring дает отрицательное значение)
            best_index = random_search.best_index_ #индекс лучшей комбинации в cv_results_
        #ниже стандартное отклонение RMSE для лучшей комбинации
            std_rmse = random_search.cv_results_['std_test_score'][best_index]
            self.models_res.append({ #сохранение результатов
                'name': name,
                'model': random_search,
                'best_params': best_params,
                'best_rmse_cv': best_rmse_cv,
                'std_rmse': std_rmse
            })

    def select_model(self):
        if not self.models_res:
            raise ValueError(f"Ошибка, моделей нету")

        best_result = None
        for mod in self.models_res:
            #сравнение по среднему RMSE на кросс-валидации(чем меньше тем лучше)
            if (best_result is None or mod['best_rmse_cv'] < best_result['best_rmse_cv']):
                best_result = mod
        #берем лучшую модель и ее параметры
        self.best_model = best_result['model'].best_estimator_
        self.best_parameters = best_result['best_params']
        self.best_rmse_cv = best_result['best_rmse_cv']
        self.best_model.fit(self.X_train, self.y_train)#обучаем эту модель на всех обучающих данных
    def score(self):
        #предсказание на тестовой выборке
       y_pred = self.best_model.predict(self.X_test)
       mse = mean_squared_error(self.y_test, y_pred)#расчет MSE
       rmse = np.sqrt(mse)#расчет RMSE
       mae = mean_absolute_error(self.y_test, y_pred)#расчет MAE
       r2 = r2_score(self.y_test, y_pred)#расчет R**2
       self.final_metrics = {
           'rmse': rmse,
           'mae': mae,
           'r2': r2
       }
       print('\nСравнение всех моделей')
       print(f"{'Модель':<25} {'Лучший RMSE(средний)':<20} {'Стандартное отклонение':<25}")
       for res in self.models_res:
            name = res['name']
            rmse_cv = res['best_rmse_cv']
            std = res['std_rmse']
            print(f"{name:<25} {rmse_cv:<20.4f} {std:<25.4f}")
       #границы диагонали на графике
       min_val = min(self.y_test.min(), y_pred.min())
       max_val = max(self.y_test.max(), y_pred.max())

       print('\nРезультаты работы AutoML конвейера')
       print('\nЛучшая модель: ', self.best_model)
       print('\nЛучшие гиперпараметры: ', self.best_parameters)
       print('\nМетрики на кросс-валидации')
       print(f"Средний RMSE: {self.best_rmse_cv:.4f}")
       print('\nМетрики на тестовой выборке')
       print(f"RMSE: {self.final_metrics['rmse']:.4f}")
       print(f"MAE: {self.final_metrics['mae']:.4f}")
       print(f"R²: {self.final_metrics['r2']:.4f}")
       #ГРАФИК 1(реальные значения против предсказанных)
       plt.figure()
       plt.scatter(self.y_test, y_pred, alpha=0.5)
       plt.plot([min_val, max_val],[min_val, max_val], color='red', linestyle='--')
       plt.xlabel('Реальные значения')
       plt.ylabel('Предсказанные значения')
       plt.title('Сравнение реальных и предсказанных значений')
       plt.savefig('prediction.png')
       plt.show()
       #ГРАФИК 2(гистограмма ошибок)
       residuals = self.y_test - y_pred
       plt.figure()
       plt.hist(residuals, bins=20, color='blue', edgecolor='black')
       plt.axvline(x=0, color='red', linestyle='--')
       plt.xlabel('Разница между реальным и предсказанным значением')
       plt.ylabel('Количество наблюдений')
       plt.title('Распределение ошибок')
       plt.savefig('residuals.png')
       plt.show()
from sklearn.datasets import fetch_california_housing, load_diabetes
data1 = fetch_california_housing()
df = pd.DataFrame(data1.data, columns=data1.feature_names)
df['MedHouseVal'] = data1.target
df.to_csv('california_housing.csv', index=False)
model = AutoMLRegressor(random_state=42, test_size=0.2, n_iter=5, cv=10)  # n_iter можно уменьшить для скорости
model.fit('california_housing.csv', target_column='MedHouseVal')

#запуск конвейера
#data2 = load_diabetes()
#df = pd.DataFrame(data2.data, columns=data2.feature_names)
#df['target'] = data2.target
#df.to_csv('diabetes.csv', index=False)
#model = AutoMLRegressor(random_state=42, n_iter=5, cv=5)
#model.fit('diabetes.csv', target_column='target')



















