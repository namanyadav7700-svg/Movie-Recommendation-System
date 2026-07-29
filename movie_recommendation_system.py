movies = {
    "Action": ["KGF", "War", "Pushpa"],
    "Comedy": ["3 Idiots", "Hera Pheri", "Golmaal"],
    "Romance": ["Sita Ramam", "DDLJ", "Aashiqui 2"],
    "Horror": ["Stree", "Bhool Bhulaiyaa", "1920"]
}

print("===== Movie Recommendation System =====")
print("Available Genres:")

for genre in movies:
    print("-", genre)

choice = input("\nEnter your favorite genre: ").title()

if choice in movies:
    print("\nRecommended Movies:")
    for movie in movies[choice]:
        print("•", movie)
else:
    print("Genre not found. Please try again.")