import tkinter as tk
import pandas as pd

movies = pd.read_csv("movies.csv")


def recommend():

    genre = genre_entry.get()

    recommendations = movies[
        movies["Genre"].str.lower() ==
        genre.lower()
    ]

    result_box.delete(1.0, tk.END)

    if len(recommendations) > 0:

        result_box.insert(
            tk.END,
            "Recommended Movies:\n\n"
        )

        for movie in recommendations["Title"]:
            result_box.insert(
                tk.END,
                f"⭐ {movie}\n"
            )

    else:

        result_box.insert(
            tk.END,
            "No movies found."
        )


def restart():

    genre_entry.delete(0, tk.END)

    result_box.delete(
        1.0,
        tk.END
    )


root = tk.Tk()
root.title("Movie Recommendation System")
root.geometry("500x550")
root.configure(bg="#0f172a")

title = tk.Label(
    root,
    text="🎬 Movie Recommendation System",
    font=("Arial", 16, "bold"),
    bg="#0f172a",
    fg="#00ff99"
)

title.pack(pady=20)

genre_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 12)
)

genre_entry.pack(pady=10)

recommend_btn = tk.Button(
    root,
    text="Recommend",
    command=recommend,
    bg="#00ff99",
    fg="black",
    font=("Arial", 11, "bold")
)

recommend_btn.pack(pady=10)

restart_btn = tk.Button(
    root,
    text="Restart",
    command=restart,
    bg="#ffcc00",
    fg="black",
    font=("Arial", 11, "bold")
)

restart_btn.pack(pady=5)

result_box = tk.Text(
    root,
    width=40,
    height=12,
    font=("Arial", 11)
)

result_box.pack(pady=20)

root.mainloop() 