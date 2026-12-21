Why this structure?
- main.py: Starts the FastAPI application.
- models/: Defines database tables.
- schemas/: Defines Pydantic request and response validation.
- routers/: Defines API endpoints.
- services/: Contains business logic.
- database.py: Handles database connection.
- tests/: Contains automated tests.

## API screenshots

Swagger UI for the incident management API:

![Incident management API overview](docs/screenshots/api-overview.png)

Example successful incident creation response:

![Create incident response](docs/screenshots/create-incident-response.png)