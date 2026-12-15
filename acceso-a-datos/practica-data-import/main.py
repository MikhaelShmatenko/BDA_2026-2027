from create_data.CreateCSV import CreateCSV
from create_data.CreateJSON import CreateJSON

NUMBER_OF_PERSONS=100
NUMBER_OF_EMPRESAS=50

def create_persons(NUMBER_OF_PERSONS):
    CreateCSV.create_persons(NUMBER_OF_PERSONS)

def create_empresas(NUMBER_OF_EMPRESAS):
    CreateCSV.create_empresas(NUMBER_OF_EMPRESAS)

def create_works_at():
    CreateCSV.create_works_at()

def create_locations():
    CreateJSON.create_locations()

def create_skills():
    CreateJSON.create_skills()

def create_has_skill():
    CreateJSON.create_has_skill()

def create_pokemon():
    CreateJSON.create_pokemon()

def create_projects():
    CreateCSV.create_projects()

def create_teams():
    CreateCSV.create_teams()

def create_works_in_team():
    CreateCSV.create_works_in_team()

def create_favourite_pokemon():
    CreateJSON.create_favourite_pokemon()
