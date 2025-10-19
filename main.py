import numpy as np
import tensorflow as tf
import customtkinter as ctk
from data import load_coffee_data

model = tf.keras.models.load_model("coffee_roast_model.keras") 
print("Model loaded successfully!")

def predict(temperature,duration):
    
    input = np.array([temperature,duration])
    input = input.reshape(-1,2)
    X , y = load_coffee_data()
    norm = tf.keras.layers.Normalization(axis = -1)
    norm.adapt(X)
    input = norm(input)

    prediction = model.predict(input)
    if prediction >= 0.5:
        prediction = "Good Coffee"

    else:
        prediction = "Bad Coffee"
        
    return prediction

class CoffeeApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Roasted Coffee Quality Checker")
        self.geometry("400x450")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        main_frame = ctk.CTkFrame(self, corner_radius=18)
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        title_font = ctk.CTkFont(family="Helvetica", size=24, weight="bold")
        label_font = ctk.CTkFont(family="Helvetica", size=14)
        entry_font = ctk.CTkFont(family="Helvetica", size=14)
        button_font = ctk.CTkFont(family="Helvetica", size=16, weight="bold")
        result_font = ctk.CTkFont(family="Helvetica", size=20, weight="bold")
        
        title_label = ctk.CTkLabel(main_frame, text="Coffee Roast Quality Predictor", font=title_font)
        title_label.pack(pady=(20, 20))

        temp_label = ctk.CTkLabel(main_frame, text="Temperature (°C)", font=label_font)
        temp_label.pack(pady=(10, 5))
        self.temp_entry = ctk.CTkEntry(main_frame, placeholder_text="e.g., 220.5", font=entry_font, width=200, height=35)
        self.temp_entry.pack()

        duration_label = ctk.CTkLabel(main_frame, text="Duration (minutes)", font=label_font)
        duration_label.pack(pady=(20, 5))
        self.duration_entry = ctk.CTkEntry(main_frame, placeholder_text="e.g., 14.5", font=entry_font, width=200, height=35)
        self.duration_entry.pack()

        predict_button = ctk.CTkButton(main_frame, text="Predict Quality", command=self.run_prediction, font=button_font, height=40, corner_radius=10)
        predict_button.pack(pady=(30, 10))

        self.result_label = ctk.CTkLabel(main_frame, text="", font=result_font)
        self.result_label.pack(pady=20)

    def run_prediction(self):
        temp_str = self.temp_entry.get()
        duration_str = self.duration_entry.get()

        if not temp_str or not duration_str:
            self.result_label.configure(text="Please fill both fields", text_color="orange")
            return
        
        try:
            temp = float(temp_str)
            duration = float(duration_str)
        except ValueError:
            self.result_label.configure(text="Invalid input. Use numbers only.", text_color="orange")
            return
            
        result_text= predict(temp, duration)
        
        self.result_label.configure(text=result_text)

if __name__ == "__main__":
    app = CoffeeApp()
    app.mainloop()
