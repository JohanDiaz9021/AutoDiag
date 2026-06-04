import tkinter as tk
from tkinter import scrolledtext
from experta import Fact
from src.chatbot import CarTroubleshooting

class ChatInterface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Automotive Diagnostic Assistant")
        self.geometry("400x600")
        self.configure(bg="#F0F0F0")

        self.chat_display = scrolledtext.ScrolledText(self, state='disabled', wrap='word', bg="#FFFFFF", fg="#333333", font=("Arial", 12), relief="flat")
        self.chat_display.pack(padx=10, pady=10, fill="both", expand=True)

        self.user_input_frame = tk.Frame(self, bg="#F0F0F0")
        self.user_input_frame.pack(side="bottom", fill="x", pady=10)

        self.user_input = tk.Entry(self.user_input_frame, font=("Arial", 12), relief="flat")
        self.user_input.pack(side="left", fill="x", expand=True, padx=10)
        self.user_input.bind("<Return>", self.process_input)

        self.send_button = tk.Button(self.user_input_frame, text="Send", command=self.process_input, bg="#007BFF", fg="#FFFFFF", font=("Arial", 12, "bold"), relief="flat")
        self.send_button.pack(side="right", padx=10)

        self.engine = CarTroubleshooting()
        self.engine.reset()
        self.facts = {}

        self.question_defs = [
            ("Is the steering or wheel loose?", "loose_steering_or_wheel"),
            ("Are the lug nuts loose?", "lug_nuts_loose"),
            ("Is the axle nut loose?", "axle_nut_loose"),
            ("Does the wheel pull after hitting a curb, pothole, or similar?", "wheel_pull"),
            ("Does the steering pull?", "steering_pulls"),
            ("Is there impact damage?", "impact_damage"),
            ("Is the steering hard?", "steering_hard"),
            ("Is the steering noisy?", "steering_noisy"),
            ("Does the car vibrate at speed?", "vibration_speed"),
            ("Does the vibration improve on tire rotation?", "tire_rotation_improves"),
            ("Do you hear clicking sounds (possible low voltage or bad connections)?", "clicks_low_voltage"),
            ("Does the starter spin?", "starter_spin"),
            ("Does the battery read over 12V?", "battery_over_12v"),
            ("Does the starter motor turn (crank)?", "starter_cranks"),
            ("Is fuel reaching the filter?", "fuel_to_filter"),
            ("Is the engine fuel-injected?", "fuel_injected"),
            ("Does the engine try to start (fire)?", "engine_fires"),
            ("Does the car start and then stall?", "start_and_stall"),
            ("Are there OBD blink codes?", "obd_codes"),
            ("Does the engine stall when you release the key?", "stalls_on_release"),
            ("Does the engine stall in the rain?", "stalls_in_rain"),
            ("Does the engine stall when warm?", "stalls_warm"),
            ("Is there spark from the coil?", "spark_from_coil"),
            ("Is it a mechanical distributor system?", "mechanical_distributor"),
        ]
        self.current_q_index = 0

        self.display_message("Bot", "Hi! I'm here to help diagnose your car issues. Let's begin!")
        self.ask_next_question()

    def should_ask(self, fact_key):
        if fact_key == "lug_nuts_loose":
            return self.facts.get("loose_steering_or_wheel", False)
        elif fact_key == "axle_nut_loose":
            return self.facts.get("loose_steering_or_wheel", False) and not self.facts.get("lug_nuts_loose", False)
        elif fact_key == "wheel_pull":
            return self.facts.get("loose_steering_or_wheel", False) and not self.facts.get("lug_nuts_loose", False) and not self.facts.get("axle_nut_loose", False)
        elif fact_key == "steering_pulls":
            return not self.facts.get("wheel_pull", False) and self.facts.get("loose_steering_or_wheel", False) and not self.facts.get("lug_nuts_loose", False) and not self.facts.get("axle_nut_loose", False)
        elif fact_key == "impact_damage":
            return self.facts.get("steering_pulls", False)
        elif fact_key == "steering_hard":
            return not self.facts.get("steering_pulls", False) and not self.facts.get("wheel_pull", False)
        elif fact_key == "steering_noisy":
            return not self.facts.get("steering_hard", False) and not self.facts.get("steering_pulls", False)
        elif fact_key == "vibration_speed":
            return not self.facts.get("steering_noisy", False) and not self.facts.get("steering_hard", False) and not self.facts.get("steering_pulls", False)
        elif fact_key == "tire_rotation_improves":
            return self.facts.get("vibration_speed", False)
        elif fact_key == "starter_spin":
            return self.facts.get("clicks_low_voltage", False)
        elif fact_key == "battery_over_12v":
            return self.facts.get("clicks_low_voltage", False) and not self.facts.get("starter_spin", False)
        elif fact_key == "fuel_to_filter":
            return self.facts.get("starter_cranks", False)
        elif fact_key == "fuel_injected":
            return self.facts.get("fuel_to_filter", False)
        elif fact_key == "start_and_stall":
            return self.facts.get("engine_fires", False)
        elif fact_key == "obd_codes":
            return self.facts.get("start_and_stall", False)
        elif fact_key == "stalls_on_release":
            return self.facts.get("start_and_stall", False) and not self.facts.get("obd_codes", False)
        elif fact_key == "stalls_warm":
            return not self.facts.get("stalls_in_rain", False)
        return True

    def display_message(self, sender, message):
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_display.configure(state='disabled')
        self.chat_display.yview(tk.END)

    def ask_next_question(self):
        while self.current_q_index < len(self.question_defs):
            question, fact_key = self.question_defs[self.current_q_index]
            if self.should_ask(fact_key):
                self.display_message("Bot", f"{question} (yes/no)")
                return
            self.current_q_index += 1

        self.display_message("Bot", "Thanks for answering all the questions. Let me analyze the information...")
        self.run_engine()

    def process_input(self, event=None):
        if self.current_q_index >= len(self.question_defs):
            return

        user_message = self.user_input.get().strip().lower()
        if not user_message:
            return

        self.display_message("You", user_message)

        if user_message in ("yes", "y"):
            self.facts[self.question_defs[self.current_q_index][1]] = True
        elif user_message in ("no", "n"):
            self.facts[self.question_defs[self.current_q_index][1]] = False
        else:
            self.display_message("Bot", "Please answer 'yes' or 'no'.")
            return

        self.user_input.delete(0, tk.END)
        self.current_q_index += 1
        self.ask_next_question()

    def run_engine(self):
        for key, value in self.facts.items():
            self.engine.declare(Fact(**{key: value}))

        self.engine.run()

        issues = [str(fact["issue"]) for fact in self.engine.facts.values() if "issue" in fact]

        if issues:
            self.display_message("Bot", "Here are the possible issues I found:")
            for issue in issues:
                self.display_message("Bot", f"- {issue}")
        else:
            self.display_message("Bot", "No issues detected. Please consult a professional mechanic for further assistance.")

if __name__ == "__main__":
    app = ChatInterface()
    app.mainloop()
