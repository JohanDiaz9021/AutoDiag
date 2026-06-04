from experta import *

class InferenceEngine(KnowledgeEngine):
    @DefFacts()
    def _initial_action(self):
        yield Fact(action="find_issue")

    @Rule(Fact(action='find_issue'), NOT(Fact(issue=W())))
    def ask_symptom(self):
        self.declare(Fact(issue=input("¿Cuál es el síntoma principal del problema del automóvil? ")))

    @Rule(Fact(issue="el motor no gira"))
    def engine_doesnt_crank(self):
        print("Posibles causas: Batería descargada, Terminales sucios, Solenoide del motor de arranque atascado.")
    
    @Rule(Fact(issue="el motor gira pero no enciende"))
    def engine_cranks_but_no_fire(self):
        print("Posibles causas: Sistema de encendido (bobina, bujías), Sistema de combustible (bomba, filtro, inyectores).")
    
    @Rule(Fact(issue="el motor arranca pero se apaga al soltar la llave"))
    def stalls_on_release(self):
        print("Posibles causas: Interruptor de encendido o circuitos relacionados.")

    @Rule(Fact(issue="el motor falla al calentarse"))
    def engine_stalls_warm(self):
        print("Posibles causas: Ajuste de ralentí, Bobina de encendido defectuosa.")
    
    @Rule(Fact(issue="sin chispa en las bujías"))
    def no_spark(self):
        print("Posibles causas: Bobina de encendido defectuosa, Distribuidor mecánico (condensadores, rotor).")
    
    @Rule(Fact(issue="sin combustible llegando al filtro"))
    def no_fuel_to_filter(self):
        print("Posibles causas: Bomba de combustible defectuosa, Filtro obstruido.")

    @Rule(Fact(issue="vapor lock"))
    def vapor_lock(self):
        print("Posibles causas: Combustible evaporado en líneas, posible sobrecalentamiento.")

    @Rule(Fact(issue="problema mecánico en el distribuidor"))
    def mechanical_distributor_issue(self):
        print("Posibles causas: Rotor defectuoso, Condensador defectuoso, Distribuidor mal ajustado.")

