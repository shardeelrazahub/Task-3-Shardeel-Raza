import tkinter as tk
from tkinter import messagebox

# Dataset
movies = {
    "Avengers": ["Action", "Sci-Fi"],
    "Interstellar": ["Sci-Fi", "Adventure"],
    "Titanic": ["Romance", "Drama"],
    "John Wick": ["Action", "Thriller"],
    "The Notebook": ["Romance", "Drama"],
    "Inception": ["Sci-Fi", "Action"]
}

categories = [
    "Action",
    "Sci-Fi",
    "Adventure",
    "Romance",
    "Drama",
    "Thriller"
]


def recommend():
    selected = []

    for cat, var in checkboxes.items():
        if var.get():
            selected.append(cat)

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select at least one interest."
        )
        return

    scores = {}

    for movie, tags in movies.items():
        score = len(set(selected) & set(tags))
        scores[movie] = score

    recommendations = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    result_text.delete("1.0", tk.END)

    result_text.insert(
        tk.END,
        f"Your Interests: {', '.join(selected)}\n\n"
    )

    result_text.insert(
        tk.END,
        "Recommended Movies:\n\n"
    )

    for movie, score in recommendations:
        if score > 0:
            result_text.insert(
                tk.END,
                f"{movie}  | Similarity Score: {score}\n"
            )


# Main Window
root = tk.Tk()
root.title("AI Recommendation System")
root.geometry("600x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="AI Recommendation System",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

instruction = tk.Label(
    root,
    text="Select your interests:"
)
instruction.pack()

checkboxes = {}

frame = tk.Frame(root)
frame.pack(pady=10)

for cat in categories:
    var = tk.BooleanVar()
    cb = tk.Checkbutton(
        frame,
        text=cat,
        variable=var
    )
    cb.pack(anchor="w")

    checkboxes[cat] = var

recommend_btn = tk.Button(
    root,
    text="Get Recommendations",
    command=recommend,
    font=("Arial", 12, "bold")
)

recommend_btn.pack(pady=10)

result_text = tk.Text(
    root,
    width=60,
    height=15
)

result_text.pack(pady=10)

root.mainloop()
