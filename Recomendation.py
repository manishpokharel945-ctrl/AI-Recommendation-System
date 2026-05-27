# AI Movie Recommendation System
# Created by Manish Pokharel

print("===================================")
print("     AI Movie Recommendation")
print("===================================")

print("\nChoose your interest:")
print("1. Action")
print("2. Comedy")
print("3. Romance")
print("4. Horror")
print("5. Sci-Fi")

choice = input("\nEnter your choice number or category name: ").lower()

print("\nRecommended Movies:")

if choice == "1" or choice == "action":
    print("- John Wick")
    print("- Mission Impossible")
    print("- Mad Max: Fury Road")

elif choice == "2" or choice == "comedy":
    print("- Home Alone")
    print("- Mr. Bean's Holiday")
    print("- The Hangover")

elif choice == "3" or choice == "romance":
    print("- Titanic")
    print("- The Notebook")
    print("- La La Land")

elif choice == "4" or choice == "horror":
    print("- The Conjuring")
    print("- Annabelle")
    print("- A Quiet Place")

elif choice == "5" or choice == "sci-fi" or choice == "science fiction":
    print("- Interstellar")
    print("- Inception")
    print("- The Matrix")

else:
    print("Sorry, no recommendation found for your choice.")
    print("Please choose from Action, Comedy, Romance, Horror, or Sci-Fi.")

print("\nThank you for using the AI Recommendation System!")