from sklearn.feature_extraction.text import CountVectorizer

# Textos de exemplo
texto1 = "Inteligência artificial é o futuro da tecnologia. Ela permite que máquinas aprendam e tomem decisões como humanos."
texto2 = "A tecnologia avança rapidamente, e a inteligência artificial está revolucionando a forma como as máquinas aprendem e agem."

# Criando o vetorizador
vetorizador = CountVectorizer().fit([texto1, texto2])

# Vetorizando os textos
vetor_texto1 = vetorizador.transform([texto1]).toarray()
vetor_texto2 = vetorizador.transform([texto2]).toarray()

# Exibindo o vocabulário único
print("Vocabulário único:", vetorizador.get_feature_names_out())

# Exibindo os vetores dos textos
print("Vetor do Texto 1:", vetor_texto1)
print("Vetor do Texto 2:", vetor_texto2)