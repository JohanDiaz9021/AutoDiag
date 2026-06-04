from pgmpy.models import DiscreteBayesianNetwork as BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

class BayesianInference:

    def __init__(self):
        self.model = BayesianNetwork([
            ('Battery', 'CarStart'),
            ('StarterMotor', 'CarStart'),
            ('FuelSystem', 'CarStart'),
            ('Ignition', 'CarStart'),
            ('Distributor', 'Ignition'),
            ('FuelPump', 'FuelSystem'),
            ('FuelFilter', 'FuelSystem'),
            ('IdleAdjustment', 'EngineStalls'),
            ('IgnitionCoil', 'EngineStalls'),
            ('OxygenSensor', 'FuelSystem'),
            ('AirFlowSensor', 'FuelSystem'),
            ('CrankshaftSensor', 'Ignition'),
            ('CoolantSystem', 'EngineOverheating'),
            ('VacuumLeaks', 'EnginePerformance'),
        ])
        self._create_cpds()
        self.inference = VariableElimination(self.model)

    def _create_cpds(self):
        cpd_battery = TabularCPD(variable='Battery', variable_card=2, values=[[0.9], [0.1]])
        cpd_starter_motor = TabularCPD(variable='StarterMotor', variable_card=2, values=[[0.85], [0.15]])
        cpd_distributor = TabularCPD(variable='Distributor', variable_card=2, values=[[0.9], [0.1]])
        cpd_fuel_pump = TabularCPD(variable='FuelPump', variable_card=2, values=[[0.9], [0.1]])
        cpd_fuel_filter = TabularCPD(variable='FuelFilter', variable_card=2, values=[[0.85], [0.15]])
        cpd_idle_adjustment = TabularCPD(variable='IdleAdjustment', variable_card=2, values=[[0.8], [0.2]])
        cpd_ignition_coil = TabularCPD(variable='IgnitionCoil', variable_card=2, values=[[0.85], [0.15]])
        cpd_oxygen_sensor = TabularCPD(variable='OxygenSensor', variable_card=2, values=[[0.9], [0.1]])
        cpd_air_flow_sensor = TabularCPD(variable='AirFlowSensor', variable_card=2, values=[[0.9], [0.1]])
        cpd_crankshaft_sensor = TabularCPD(variable='CrankshaftSensor', variable_card=2, values=[[0.95], [0.05]])
        cpd_coolant_system = TabularCPD(variable='CoolantSystem', variable_card=2, values=[[0.85], [0.15]])
        cpd_vacuum_leaks = TabularCPD(variable='VacuumLeaks', variable_card=2, values=[[0.8], [0.2]])

        cpd_fuel_system = TabularCPD(
            variable='FuelSystem', variable_card=2,
            values=[
                [0.98, 0.85, 0.80, 0.70, 0.85, 0.70, 0.65, 0.50,
                 0.90, 0.75, 0.70, 0.55, 0.70, 0.55, 0.50, 0.30],
                [0.02, 0.15, 0.20, 0.30, 0.15, 0.30, 0.35, 0.50,
                 0.10, 0.25, 0.30, 0.45, 0.30, 0.45, 0.50, 0.70]
            ],
            evidence=['FuelPump', 'FuelFilter', 'OxygenSensor', 'AirFlowSensor'],
            evidence_card=[2, 2, 2, 2]
        )

        cpd_ignition = TabularCPD(
            variable='Ignition', variable_card=2,
            values=[
                [0.98, 0.85, 0.80, 0.60],
                [0.02, 0.15, 0.20, 0.40]
            ],
            evidence=['CrankshaftSensor', 'Distributor'],
            evidence_card=[2, 2]
        )

        cpd_car_start = TabularCPD(
            variable='CarStart', variable_card=2,
            values=[
                [0.99, 0.98, 0.97, 0.95, 0.96, 0.93, 0.92, 0.85,
                 0.95, 0.90, 0.85, 0.70, 0.60, 0.30, 0.20, 0.01],
                [0.01, 0.02, 0.03, 0.05, 0.04, 0.07, 0.08, 0.15,
                 0.05, 0.10, 0.15, 0.30, 0.40, 0.70, 0.80, 0.99]
            ],
            evidence=['Battery', 'StarterMotor', 'FuelSystem', 'Ignition'],
            evidence_card=[2, 2, 2, 2]
        )

        cpd_engine_stalls = TabularCPD(
            variable='EngineStalls', variable_card=2,
            values=[
                [0.95, 0.70, 0.75, 0.30],
                [0.05, 0.30, 0.25, 0.70]
            ],
            evidence=['IdleAdjustment', 'IgnitionCoil'],
            evidence_card=[2, 2]
        )

        cpd_engine_overheating = TabularCPD(
            variable='EngineOverheating', variable_card=2,
            values=[
                [0.92, 0.40],
                [0.08, 0.60]
            ],
            evidence=['CoolantSystem'],
            evidence_card=[2]
        )

        cpd_engine_performance = TabularCPD(
            variable='EnginePerformance', variable_card=2,
            values=[
                [0.85, 0.45],
                [0.15, 0.55]
            ],
            evidence=['VacuumLeaks'],
            evidence_card=[2]
        )

        self.model.add_cpds(
            cpd_battery, cpd_starter_motor, cpd_fuel_system, cpd_crankshaft_sensor,
            cpd_ignition, cpd_distributor, cpd_fuel_pump, cpd_fuel_filter,
            cpd_car_start, cpd_engine_stalls, cpd_idle_adjustment, cpd_ignition_coil,
            cpd_oxygen_sensor, cpd_air_flow_sensor, cpd_coolant_system,
            cpd_vacuum_leaks, cpd_engine_overheating, cpd_engine_performance
        )
        assert self.model.check_model()

    def infer(self, evidence):
        return self.inference.map_query(variables=['CarStart'], evidence=evidence)
