# Spam detection service

Сервис для детекции спама. В основе лежит наивный байесовский классификатор с tf-idf и биграммами. Модель была обучена в отдельном ноутбуке, а для API используется сохраненный пайплайн.

В качестве датасета для обучения модели использовался https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset.
Данные были разделены на train/val/test в отношении 70/15/15. Векторизация была проведена только на train.

В ходе разведочного анализа исследовались много фич, в том числе длина сообщений, частоты слов, цифры, ссылки и денежные символы. Из-за дисбаланса классов основной метрикой была выбрана F1 score для класса spam.

| Модель | Precision | Recall | F1-score |
| --- | ---: | ---: | ---: |
| **MultinomialNB + TF-IDF** | **0.9890** | **0.9184** | **0.9524** |
| MultinomialNB + BoW (tuned) | 0.9783 | 0.9184 | 0.9474 |
| MultinomialNB + BoW | 0.9778 | 0.8980 | 0.9362 |
| MultinomialNB + TF-IDF (tuned) | 0.9884 | 0.8673 | 0.9239 |
| Logistic Regression (balanced) | 0.9247 | 0.8776 | 0.9005 |
| ComplementNB | 0.9529 | 0.8265 | 0.8852 |
| Logistic Regression | 0.9865 | 0.7449 | 0.8488 |
| MultinomialNB + TF-IDF | 1.0000 | 0.5816 | 0.7355 |

Лучшее всего на F1 на валидации показала себя MultinomialNB с TF-IDF, униграммами и биграммами (ngram_range=(1, 2), alpha=0.01). Эту конфигурацию было принято решение сохранить для дальнейшего использования в API.

Результаты
| Метрика | Значение |
| --- | ---: |
| Accuracy | 0.9936 |
| Precision | 0.9794 |
| Recall | 0.9694 |
| F1-score | 0.9744 |
| Average Precision | 0.9876 |
| ROC-AUC | 0.9958 |

# Quick start

```bash
docker compose up --build
```
Сваггер на http://localhost:8080/docs.

# Tech stack
Python, NumPy, Pandas, SciPy, Scikit-learn, Matplotlib, Seaborn, Jupyter, Joblib, FastAPI, Pydantic, Uvicorn, Docker, Docker Compose.
