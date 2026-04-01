def clean_excel(file): df = pd.read_excel(file) df = df.dropna(how="all").dropna(axis=1, how="all") return df

=========================

README.md (draft)

=========================

"""

AgroScore AI

AI система скоринга заявок на субсидии.

Возможности:

Ранжирование заявок

Explainable AI

Risk scoring


Запуск:

streamlit run app.py

Ограничения:

Требует исторические данные

Не заменяет решение комиссии """
