from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Textos
texto1 = "Inteligência artificial é o futuro da tecnologia. Ela permite que máquinas aprendam e tomem decisões como humanos."
texto2 = "A tecnologia avança rapidamente, e a inteligência artificial está revolucionando a forma como as máquinas aprendem e agem."

# Vetorização dos textos
vetorizador = CountVectorizer().fit_transform([texto1, texto2])

# Calculando a similaridade do cosseno
similaridade = cosine_similarity(vetorizador[0], vetorizador[1])

print(f"Similaridade do Cosseno: {similaridade[0][0]:.2f}")