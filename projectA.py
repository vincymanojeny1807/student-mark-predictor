import pandas as pd
from sklearn.linear_model import LinearRegression
import tkinter as tk

# Data
data = {
    'StudyHours': [1, 2, 3, 4, 5, 6, 7],
    'Marks': [30, 40, 50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

X = df[['StudyHours']]
y = df['Marks']

model = LinearRegression()
model.fit(X, y)

# Function
def predict():
    try:
        hours = float(entry.get())
        result = model.predict([[hours]])
        label_result.config(text=f"Predicted Marks: {round(result[0],2)}")
    except:
        label_result.config(text="Enter valid number")

# GUI
window = tk.Tk()
window.title("Student Marks Predictor")
window.geometry("500x400")
window.configure(bg="#f0f8ff")

tk.Label(window, text="Student Marks Predictor", font=("Arial", 18, "bold"), bg="#f0f8ff").pack(pady=20)

tk.Label(window, text="Enter Study Hours", font=("Arial", 12), bg="#f0f8ff").pack()

entry = tk.Entry(window, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(window, text="Predict", font=("Arial", 12), bg="#4CAF50", fg="white", command=predict).pack(pady=10)

label_result = tk.Label(window, text="", font=("Arial", 14), bg="#f0f8ff")
label_result.pack(pady=20)

window.mainloop()