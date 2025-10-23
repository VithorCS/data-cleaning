import pandas as pd

# 1. Ler o dataset
df = pd.read_csv("data.csv")
print("🔹 Dataset original:")
print(df)

# 2. Verificar valores ausentes
print("\n🔹 Valores ausentes por coluna:")
print(df.isnull().sum())

# 3. Remover duplicatas
df = df.drop_duplicates()

# 4. Tratar valores ausentes
df['age'] = df['age'].fillna(df['age'].mean())  # preencher média
df['city'] = df['city'].fillna("Desconhecida")
df['salary'] = df['salary'].fillna(df['salary'].mean())
df['name'] = df['name'].fillna("Sem nome")

# 5. Padronizar capitalização de strings
df['city'] = df['city'].str.title()
df['name'] = df['name'].str.title()

# 6. Verificar e remover outliers (exemplo simples)
q1 = df['salary'].quantile(0.25)
q3 = df['salary'].quantile(0.75)
iqr = q3 - q1
limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr
df = df[(df['salary'] >= limite_inferior) & (df['salary'] <= limite_superior)]

# 7. Salvar dataset limpo
df.to_csv("data_cleaned.csv", index=False)

print("\n✅ Dataset limpo salvo em 'data_cleaned.csv'!")
print(df)
