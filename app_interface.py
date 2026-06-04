from flask import Flask, request, jsonify, render_template, make_response
from src.chatbot import CarTroubleshooting
from experta import Fact
import uuid
from src.database import Database

app = Flask(__name__)
db = Database()

question_defs = [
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


def should_ask(fact_key, facts):
    if fact_key == "lug_nuts_loose":
        return facts.get("loose_steering_or_wheel", False)
    elif fact_key == "axle_nut_loose":
        return facts.get("loose_steering_or_wheel", False) and not facts.get("lug_nuts_loose", False)
    elif fact_key == "wheel_pull":
        return facts.get("loose_steering_or_wheel", False) and not facts.get("lug_nuts_loose", False) and not facts.get("axle_nut_loose", False)
    elif fact_key == "steering_pulls":
        return not facts.get("wheel_pull", False) and facts.get("loose_steering_or_wheel", False) and not facts.get("lug_nuts_loose", False) and not facts.get("axle_nut_loose", False)
    elif fact_key == "impact_damage":
        return facts.get("steering_pulls", False)
    elif fact_key == "steering_hard":
        return not facts.get("steering_pulls", False) and not facts.get("wheel_pull", False)
    elif fact_key == "steering_noisy":
        return not facts.get("steering_hard", False) and not facts.get("steering_pulls", False)
    elif fact_key == "vibration_speed":
        return not facts.get("steering_noisy", False) and not facts.get("steering_hard", False) and not facts.get("steering_pulls", False)
    elif fact_key == "tire_rotation_improves":
        return facts.get("vibration_speed", False)
    elif fact_key == "starter_spin":
        return facts.get("clicks_low_voltage", False)
    elif fact_key == "battery_over_12v":
        return facts.get("clicks_low_voltage", False) and not facts.get("starter_spin", False)
    elif fact_key == "fuel_to_filter":
        return facts.get("starter_cranks", False)
    elif fact_key == "fuel_injected":
        return facts.get("fuel_to_filter", False)
    elif fact_key == "start_and_stall":
        return facts.get("engine_fires", False)
    elif fact_key == "obd_codes":
        return facts.get("start_and_stall", False)
    elif fact_key == "stalls_on_release":
        return facts.get("start_and_stall", False) and not facts.get("obd_codes", False)
    elif fact_key == "stalls_warm":
        return not facts.get("stalls_in_rain", False)
    return True


def parse_facts(inputs):
    facts = {}
    input_idx = 0
    for _, fact_key in question_defs:
        if input_idx >= len(inputs):
            break
        if should_ask(fact_key, facts):
            val = inputs[input_idx].strip().lower() == 'yes'
            facts[fact_key] = val
            input_idx += 1
    return facts


def find_next_question_index(inputs):
    facts = {}
    input_idx = 0
    for q_idx, (_, fact_key) in enumerate(question_defs):
        if input_idx >= len(inputs):
            break
        if should_ask(fact_key, facts):
            val = inputs[input_idx].strip().lower() == 'yes'
            facts[fact_key] = val
            input_idx += 1
    for q_idx, (_, fact_key) in enumerate(question_defs):
        if fact_key not in facts and should_ask(fact_key, facts):
            return q_idx
    return len(question_defs)


@app.route('/')
def home():
    user_id = request.cookies.get('user_id')
    if not user_id:
        user_id = str(uuid.uuid4())
    response = make_response(render_template('index.html'))
    response.set_cookie('user_id', user_id)
    return response


@app.route('/get_response', methods=['POST'])
def get_response():
    user_input = request.json.get('message')
    user_id = request.cookies.get('user_id')

    inputs = user_input.split(',') if user_input else []

    next_idx = find_next_question_index(inputs)
    if next_idx < len(question_defs):
        next_question = question_defs[next_idx][0]
        db.log_conversation(user_id, user_input, next_question)
        return jsonify({'response': next_question})

    engine = CarTroubleshooting()
    engine.reset()

    facts = parse_facts(inputs)
    for key, value in facts.items():
        engine.declare(Fact(**{key: value}))

    engine.run()

    diagnoses = [fact['issue'] for fact in engine.facts.values() if 'issue' in fact]
    response = 'Diagnoses: ' + ', '.join(diagnoses) if diagnoses else 'No diagnosis found.'

    db.log_conversation(user_id, user_input, response)
    return jsonify({'response': response})


@app.route('/start', methods=['GET'])
def start():
    return jsonify({'response': question_defs[0][0]})


if __name__ == "__main__":
    app.run(debug=True)
