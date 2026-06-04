from experta import KnowledgeEngine, Fact, Rule, DefFacts

class CarTroubleshooting(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.current_question = None  # Initialize current_question

    def get_next_question(self):
        """Fetch the next unanswered question."""
        for fact in self.facts.values():
            if isinstance(fact, Fact) and "question" in fact:
                self.current_question = fact["question"]
                return self.current_question
        return None

    @DefFacts()
    def initial_facts(self):
        yield Fact(action="diagnose")
        print("Expert system initialized for diagnosing steering and vibration problems.")

    # Flow for Loose Steering or Wheel
    @Rule(Fact(action="diagnose"), Fact(loose_steering_or_wheel=True))
    def ask_lug_nuts(self):
        self.declare(Fact(question="Are lug nuts loose?"))
        print("Question: Are lug nuts loose?")

    @Rule(Fact(question="Are lug nuts loose?"), Fact(lug_nuts_loose=True))
    def tighten_lug_nuts(self):
        self.declare(Fact(issue="Tighten lug nuts and ensure they are not cross-threaded."))
        print("Diagnosis: Tighten the wheel nuts and make sure they are not crossed.")

    @Rule(Fact(question="Are lug nuts loose?"), Fact(lug_nuts_loose=False))
    def ask_axle_nut(self):
        self.declare(Fact(question="Is the axle nut loose?"))
        print("Question: Is the axle nut loose?")

    @Rule(Fact(question="Is the axle nut loose?"), Fact(axle_nut_loose=True))
    def check_bearing(self):
        self.declare(Fact(issue="Check the bearing, torque the nut, and install the cotter pin and lock."))
        print("Diagnosis: Check the bearing, tighten the nut and fit the pin and lock.")

    @Rule(Fact(question="Is the axle nut loose?"), Fact(axle_nut_loose=False))
    def ask_wheel_pull(self):
        self.declare(Fact(question="Does the wheel pull after hitting a curb, pothole, or similar?"))

    @Rule(Fact(question="Does the wheel pull after hitting a curb, pothole, or similar?"), Fact(wheel_pull=True))
    def bent_part(self):
        self.declare(Fact(issue="A bent part is likely the issue."))
        print("Diagnosis: A bent part is likely the problem.")

    @Rule(Fact(question="Does the wheel pull after hitting a curb, pothole, or similar?"), Fact(wheel_pull=False))
    def ask_steering_pull(self):
        self.declare(Fact(question="Steering pulls?"))

    # Flow for Steering Pulls
    @Rule(Fact(question="Steering pulls?"), Fact(steering_pulls=True))
    def ask_impact_damage(self):
        self.declare(Fact(question="Is there impact damage?"))

    @Rule(Fact(question="Is there impact damage?"), Fact(impact_damage=True))
    def check_tire_wear(self):
        self.declare(Fact(issue="Check for uneven tire wear."))
        print("Diagnosis: Check for uneven tire wear.")

    @Rule(Fact(question="Is there impact damage?"), Fact(impact_damage=False))
    def replace_strut(self):
        self.declare(Fact(issue="Replace the strut, spring, or retainers as needed, then re-align."))
        print("Diagnosis: Replace strut, spring or retainers as necessary, then realign.")

    @Rule(Fact(question="Steering pulls?"), Fact(steering_pulls=False))
    def ask_steering_hard(self):
        self.declare(Fact(question="Steering hard?"))

    # Flow for Steering Hard
    @Rule(Fact(question="Steering hard?"), Fact(steering_hard=True))
    def check_power_steering(self):
        self.declare(Fact(issue="Check the power steering pump, belt, and tire inflation."))
        print("Diagnosis: Check the power steering pump, belt, and tire inflation.")

    @Rule(Fact(question="Steering hard?"), Fact(steering_hard=False))
    def ask_steering_noisy(self):
        self.declare(Fact(question="Steering noisy?"))

    # Flow for Steering Noisy
    @Rule(Fact(question="Steering noisy?"), Fact(steering_noisy=True))
    def check_power_steering_leak(self):
        self.declare(Fact(issue="Check for a power steering leak. Inspect the pump, lines, and rack seals. Replace or rebuild as necessary."))
        print("Diagnóstico: Verifique si hay una fuga en la dirección asistida. Inspeccione la bomba, las líneas y los sellos del rack. Reemplace o reconstruya según sea necesario.")

    @Rule(Fact(question="Steering noisy?"), Fact(steering_noisy=False))
    def normal_noise(self):
        self.declare(Fact(issue="Some noise is normal for power steering, but check the pump for other issues."))
        print("Diagnosis: Some noise is normal for power steering, but check the pump for other problems.")

    @Rule(Fact(question="Steering noisy?"), Fact(steering_noisy=False))
    def ask_vibration_speed(self):
        self.declare(Fact(question="Vibration at speed?"))

    # Flow for Vibration at Speed
    @Rule(Fact(question="Vibration at speed?"), Fact(vibration_speed=True))
    def ask_tire_rotation(self):
        self.declare(Fact(question="Does it improve on tire rotation?"))

    @Rule(Fact(question="Does it improve on tire rotation?"), Fact(tire_rotation_improves=True))
    def rebalance_tires(self):
        self.declare(Fact(issue="Rebalance the tires."))
        print("Diagnosis: Rebalance the tires.")

    @Rule(Fact(question="Does it improve on tire rotation?"), Fact(tire_rotation_improves=False))
    def inspect_tire_damage(self):
        self.declare(Fact(issue="Inspect for tire damage or a bent rim. If visual inspection confirms damage, replace the tire or rim."))
        print("Diagnosis: Inspect the tires for damage or a bent rim. If the visual inspection confirms damage, replace the tire or rim.")

    @Rule(Fact(question="Vibration at speed?"), Fact(vibration_speed=False))
    def ask_vibration_stationary(self):
        self.declare(Fact(question="If the vibration occurs when the car isn’t moving, the issue is engine or transmission/transaxle-related."))

    # Flow for Lower Ball Joint
    @Rule(Fact(question="Lower ball joint bad?"), Fact(lower_ball_joint_bad=True))
    def replace_ball_joint(self):
        self.declare(Fact(issue="Replace the ball joint."))
        print("Diagnosis: Replace the lower ball joint.")

    @Rule(Fact(question="Lower ball joint bad?"), Fact(lower_ball_joint_bad=False))
    def ask_tie_rod(self):
        self.declare(Fact(question="Tie-rod loose?"))

    # Flow for Tie-Rod
    @Rule(Fact(question="Tie-rod loose?"), Fact(tie_rod_loose=True))
    def check_tie_rod(self):
        self.declare(Fact(issue="Check the joint with the steering knuckle. Mark the alignment position and replace it if needed. If the problem persists, inspect the inner tie or rack problem."))
        print("Diagnosis: Check the joint with the steering knuckle. Mark the alignment position and replace if necessary. If the problem persists, inspect the inner joint or rack problem.")

    @Rule(Fact(question="Tie-rod loose?"), Fact(tie_rod_loose=False))
    def ask_steering_coupling(self):
        self.declare(Fact(question="Steering coupling tight?"))

    # Flow for Steering Coupling
    @Rule(Fact(question="Steering coupling tight?"), Fact(steering_coupling_tight=False))
    def repair_coupling(self):
        self.declare(Fact(issue="Repair coupling."))
        print("Diagnosis: Repair the coupling.")

    @Rule(Fact(question="Steering coupling tight?"), Fact(steering_coupling_tight=True))
    def ask_rack_mounting(self):
        self.declare(Fact(question="Rack mounting loose?"))

   # Flow for Diagnosing Failure to Start and Run
    @Rule(Fact(action="diagnose"), Fact(clicks_low_voltage=True))
    def ask_starter_spin(self):
        self.declare(Fact(question="Does the starter spin?"))

    @Rule(Fact(question="Does the starter spin?"), Fact(starter_spin=True))
    def solenoid_issue(self):
        self.declare(Fact(issue="The solenoid may be stuck, not powered, or there may be missing teeth on the flywheel."))
        print("Diagnosis: The solenoid may be stuck, no power, or there may be missing teeth on the flywheel.")

    @Rule(Fact(question="Does the starter spin?"), Fact(starter_spin=False))
    def ask_battery_voltage(self):
        self.declare(Fact(question="Does the battery read over 12V?"))

    @Rule(Fact(question="Does the battery read over 12V?"), Fact(battery_over_12v=True))
    def clean_battery_terminals(self):
        self.declare(Fact(issue="Clean battery terminals and connectors, including engine ground."))
        print("Diagnosis: Clean the battery terminals and connectors, including the engine ground connection.")

    @Rule(Fact(question="Does the battery read over 12V?"), Fact(battery_over_12v=False))
    def jump_start(self):
        self.declare(Fact(issue="Jump-start or pop-start the car and check if the battery is charging."))
        print("Diagnostics: Jump start the car or push start it and check if the battery is charging.")

    @Rule(Fact(action="diagnose"), Fact(starter_cranks=False))
    def check_spark_plugs(self):
        self.declare(Fact(issue="Check for spark to plugs."))
        print("Diagnosis: Check for spark at the spark plugs.")

    @Rule(Fact(action="diagnose"), Fact(starter_cranks=True))
    def ask_fuel_to_filter(self):
        self.declare(Fact(question="Is there fuel to the filter?"))

    @Rule(Fact(question="Is there fuel to the filter?"), Fact(fuel_to_filter=False))
    def check_fuel_issues(self):
        self.declare(Fact(issue="Check for vapor lock, fuel pump issues, or blockage."))
        print("Diagnostics: Check for vapor lock, fuel pump problems, or blockages.")

    @Rule(Fact(question="Is there fuel to the filter?"), Fact(fuel_to_filter=True))
    def ask_fuel_injected(self):
        self.declare(Fact(question="Is the engine fuel-injected?"))

    @Rule(Fact(question="Is the engine fuel-injected?"), Fact(fuel_injected=True))
    def inspect_throttle_body(self):
        self.declare(Fact(issue="Inspect the throttle body for a single-point injection issue or perform an electronic multi-point diagnostic."))
        print("Diagnosis: Inspect the throttle body for a single point injection problem or perform a multi-point electronic diagnosis.")

    @Rule(Fact(question="Is the engine fuel-injected?"), Fact(fuel_injected=False))
    def try_starter_spray(self):
        self.declare(Fact(issue="Try starter spray in the carburetor with the throttle open."))
        print("Diagnosis: Try using starting spray on the carburetor with the throttle open.")

    @Rule(Fact(action="diagnose"), Fact(engine_fires=False))
    def check_ignition_system(self):
        self.declare(Fact(issue="Inspect the ignition system for spark from the coil."))
        print("Diagnosis: Check the ignition system for spark from the coil.")

    @Rule(Fact(action="diagnose"), Fact(engine_fires=True))
    def ask_start_and_stall(self):
        self.declare(Fact(question="Does it start and stall?"))

    @Rule(Fact(question="Does it start and stall?"), Fact(start_and_stall=True))
    def ask_obd_codes(self):
        self.declare(Fact(question="Check for OBD blink codes?"))

    @Rule(Fact(question="Check for OBD blink codes?"), Fact(obd_codes=True))
    def use_obd_tool(self):
        self.declare(Fact(issue="Use an OBD II tool or blink-code access method."))
        print("Diagnostics: Use an OBD II tool or the blink code access method.")

    @Rule(Fact(question="Check for OBD blink codes?"), Fact(obd_codes=False))
    def ask_stalls_on_release(self):
        self.declare(Fact(question="Stalls on key release?"))

    @Rule(Fact(question="Stalls on key release?"), Fact(stalls_on_release=True))
    def inspect_ignition_run_circuit(self):
        self.declare(Fact(issue="Inspect the ignition 'run' circuit or the column key switch. Ring out with a meter."))
        print("Diagnosis: Inspect the ignition 'run' circuit or column key switch. Check with a meter.")

    @Rule(Fact(question="Stalls on key release?"), Fact(stalls_on_release=False))
    def check_other_stalling_conditions(self):
        self.declare(Fact(issue="Check for other stalling conditions like warm or cold engine scenarios."))
        print("Diagnostics: Check for other shutdown conditions such as hot or cold engine scenarios.")

    @Rule(Fact(action="diagnose"), Fact(stalls_in_rain=True))
    def check_cracked_coils(self):
        self.declare(Fact(issue="Check for cracked coils or distributors. Look for visible electrical arcing while running in the dark."))
        print("Diagnosis: Check for cracked coils or distributors. Look for visible electrical arcs while the engine is running in the dark.")

    @Rule(Fact(action="diagnose"), Fact(stalls_in_rain=False))
    def ask_stalls_warm(self):
        self.declare(Fact(question="Stalls warm?"))

    @Rule(Fact(question="Stalls warm?"), Fact(stalls_warm=True))
    def adjust_idle(self):
        self.declare(Fact(issue="Adjust the idle, blow out the fuel filter, and inspect the fuel pump output. Also, check for vacuum leaks or sensor failures."))
        print("Diagnostics: Adjust the idle speed, blow out the fuel filter, and check the fuel pump output. Also check for vacuum leaks or sensor failures.")

    @Rule(Fact(question="Stalls warm?"), Fact(stalls_warm=False))
    def check_cold_stalling(self):
        self.declare(Fact(issue="On cold stalling, inspect the choke, EGR system, or check for vacuum leaks."))
        print("Diagnosis: For cold shutdown, inspect choke, EGR system or check for vacuum leaks.")

    @Rule(Fact(action="diagnose"), Fact(spark_from_coil=False))
    def check_coil_voltage(self):
        self.declare(Fact(issue="Check for 12V+ at the coil primary."))
        print("Diagnosis: Check for 12V+ on the coil primary.")

    @Rule(Fact(action="diagnose"), Fact(spark_from_coil=True))
    def test_coil(self):
        self.declare(Fact(issue="Test the coil for internal shorts and check the secondary output with resistance."))
        print("Diagnostics: Test the coil for internal shorts and check the secondary output with resistance.")

    @Rule(Fact(action="diagnose"), Fact(spark_from_coil=False))
    def inspect_ignition_wiring(self):
        self.declare(Fact(issue="Inspect ignition system wiring and voltage regulator."))
        print("Diagnosis: Inspect the ignition system wiring and voltage regulator.")

    @Rule(Fact(action="diagnose"), Fact(mechanical_distributor=True))
    def check_distributor(self):
        self.declare(Fact(issue="Check the condenser, points, or the magnetic pick-up, rotor, or cap for damage."))
        print("Diagnosis: Check the condenser, points or magnetic pickup, rotor or cap for damage.")

    @Rule(Fact(action="diagnose"), Fact(mechanical_distributor=False))
    def electronic_distribution(self):
        self.declare(Fact(issue="For electronic distribution, refer to the model manual for diagnostic checks."))
        print("Diagnosis: For electronic distribution, refer to the model manual for diagnosis.")

def ask_yes_no(question):
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ('yes', 'no'):
            return answer == 'yes'
        print("Invalid input. Please answer 'yes' or 'no'.")


def user_interface():
    engine = CarTroubleshooting()
    engine.reset()

    print("Welcome to the Automotive Diagnostic Assistant!")
    print("Answer the following questions to diagnose your car problem.\n")

    facts = {}

    # Top-level symptoms
    facts['loose_steering_or_wheel'] = ask_yes_no("Is the steering or wheel loose?")
    facts['clicks_low_voltage'] = ask_yes_no("Do you hear clicking sounds (possible low voltage or bad connections)?")
    facts['starter_cranks'] = ask_yes_no("Does the starter motor turn (crank)?")
    facts['engine_fires'] = ask_yes_no("Does the engine try to start (fire)?")
    facts['stalls_in_rain'] = ask_yes_no("Does the engine stall in the rain?")
    facts['spark_from_coil'] = ask_yes_no("Is there spark from the coil?")
    facts['mechanical_distributor'] = ask_yes_no("Is it a mechanical distributor system?")

    # Steering / wheel branch
    if facts['loose_steering_or_wheel']:
        facts['lug_nuts_loose'] = ask_yes_no("Are the lug nuts loose?")
        if not facts['lug_nuts_loose']:
            facts['axle_nut_loose'] = ask_yes_no("Is the axle nut loose?")
            if not facts['axle_nut_loose']:
                facts['wheel_pull'] = ask_yes_no("Does the wheel pull after hitting a curb, pothole, or similar?")
                if not facts['wheel_pull']:
                    facts['steering_pulls'] = ask_yes_no("Does the steering pull?")
                    if facts['steering_pulls']:
                        facts['impact_damage'] = ask_yes_no("Is there impact damage?")
                    else:
                        facts['steering_hard'] = ask_yes_no("Is the steering hard?")
                        if not facts['steering_hard']:
                            facts['steering_noisy'] = ask_yes_no("Is the steering noisy?")
                            if not facts['steering_noisy']:
                                facts['vibration_speed'] = ask_yes_no("Does the car vibrate at speed?")
                                if facts['vibration_speed']:
                                    facts['tire_rotation_improves'] = ask_yes_no("Does it improve on tire rotation?")

    # Clicks / low voltage branch
    if facts['clicks_low_voltage']:
        facts['starter_spin'] = ask_yes_no("Does the starter spin?")
        if not facts['starter_spin']:
            facts['battery_over_12v'] = ask_yes_no("Does the battery read over 12V?")

    # Starter cranks branch
    if facts['starter_cranks']:
        facts['fuel_to_filter'] = ask_yes_no("Is fuel reaching the filter?")
        if facts['fuel_to_filter']:
            facts['fuel_injected'] = ask_yes_no("Is the engine fuel-injected?")

    # Engine fires branch
    if facts['engine_fires']:
        facts['start_and_stall'] = ask_yes_no("Does the car start and then stall?")
        if facts['start_and_stall']:
            facts['obd_codes'] = ask_yes_no("Are there OBD blink codes?")
            if not facts['obd_codes']:
                facts['stalls_on_release'] = ask_yes_no("Does the engine stall when you release the key?")

    # Stalling branch
    if not facts['stalls_in_rain']:
        facts['stalls_warm'] = ask_yes_no("Does the engine stall when warm?")

    # Declare all collected facts
    for key, value in facts.items():
        engine.declare(Fact(**{key: value}))

    print("\nProcessing information...")
    engine.run()

    diagnoses = [fact['issue'] for fact in engine.facts.values() if 'issue' in fact]
    if not diagnoses:
        print("No specific diagnosis found. Please consult a professional mechanic.")
    else:
        print("\nPossible issues found:")
        for diag in diagnoses:
            print(f"- {diag}")


if __name__ == "__main__":
    user_interface()