from data.db_operations import Neo4jCRUD

def main():
    uri = "bolt://localhost:7687"
    user = "neo4j"
    password = "adminneo4j"

    neo4j_crud = Neo4jCRUD(uri, user, password)

    neo4j_crud.create_constraints()
    print("Constraints creados")

    neo4j_crud.create_nodes()
    print("Nodos creados")

if __name__ == "__main__":
    main()