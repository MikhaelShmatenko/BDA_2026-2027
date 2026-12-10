from neo4j import GraphDatabase

class Neo4jCRUD:
    def __init__(self, uri, user, password):
        self._uri = uri
        self._user = user
        self._password = password
        self._driver = GraphDatabase.driver(self._uri, auth=(self._user, self._password))

    def close(self):
        if self._driver is not None:
            self._driver.close()

    # Creación de constraints

    def create_constraints(self):
        with self._driver.session() as session:
            session.execute_write(self._create_constraint, "City", "cityId")
            session.execute_write(self._create_constraint, "Festival", "festivalId")
            session.execute_write(self._create_constraint, "Stage", "stageId")
            session.execute_write(self._create_constraint, "Attendee", "attendeeId")
            session.execute_write(self._create_constraint, "Artist", "artistId")

    @staticmethod
    def _create_constraint(tx, label, property):
        query = (
            f"CREATE CONSTRAINT {label.lower()}_{property} IF NOT EXISTS "
            f"FOR (n:{label}) REQUIRE n.{property} IS UNIQUE"
        )
        tx.run(query)

    # Creacion de nodos

    def create_nodes(self):
        with self._driver.session() as session:
            session.execute_write(self._create_cities)
            session.execute_write(self._create_festivals)
            session.execute_write(self._create_stages)
            session.execute_write(self._create_attendees)
            session.execute_write(self._create_artists)

    @staticmethod
    def _create_cities(tx):
        query = (
            "LOAD CSV WITH HEADERS FROM 'file:///cities.csv' AS row "
            "MERGE (c:City {cityId: row.cityId}) "
            "SET c.name = row.name, "
            "   c.country = row.country, "
            "   c.population = toInteger(row.population)"
        )
        tx.run(query)

    @staticmethod
    def _create_festivals(tx):
        query = (
            "LOAD CSV WITH HEADERS FROM 'file:///festivals.csv' AS row "
            "MERGE (f:Festival {festivalId: row.festivalId}) "
            "SET f.name = row.name, "
            "    f.year = toInteger(row.year), "
            "    f.startDate = date(row.startDate), "
            "    f.endDate = date(row.endDate)"
        )
        tx.run(query)

    @staticmethod
    def _create_stages(tx):
        query = (
            "LOAD CSV WITH HEADERS FROM 'file:///stages.csv' AS row "
            "MERGE (s:Stage {stageId: row.stageId}) "
            "SET s.name = row.name, "
            "    s.capacity = toInteger(row.capacity)"
        )
        tx.run(query)

    @staticmethod
    def _create_attendees(tx):
        query = (
            "LOAD CSV WITH HEADERS FROM 'file:///attendees.csv' AS row "
            "MERGE (a:Attendee {attendeeId: row.attendeeId}) "
            "SET a.firstName = row.firstName, "
            "    a.lastName = row.lastName, "
            "    a.birthYear = toInteger(row.birthYear), "
            "    a.homeCity = row.homeCity"
        )
        tx.run(query)

    @staticmethod
    def _create_artists(tx):
        query = (
            "CALL apoc.load.json('file:///artists.json') YIELD value "
            "MERGE (a:Artist {artistId: value.id}) "
            "SET a.name = value.name, "
            "    a.genre = value.genre, "
            "    a.country = value.country, "
            "    a.formedYear = value.formedYear, "
            "    a.active = value.active"
        )
        tx.run(query)

    # Creación de relaciones

    # Creacion de consultas