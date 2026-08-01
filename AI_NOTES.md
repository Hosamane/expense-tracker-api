# AI Usage Summary

I used AI tools (Claude and GitHub Copilot) as development assistants throughout this project. AI was primarily used to discuss project architecture, review implementation ideas, explain FastAPI features, and suggest improvements. All code was reviewed, integrated, tested, and modified by me before being included in the project.

## 1. AI-Generated vs. Manually Written

### AI-Assisted
AI was used to help with:
- Designing the overall layered architecture (routes, services, repository, storage)
- FastAPI endpoint structure and routing patterns
- Pydantic model suggestions for request/response schemas
- Test case examples using pytest and TestClient
- Improving the OpenAPI/Swagger documentation structure
- Suggestions for the README and project documentation

### Written and Integrated by Me
I implemented and integrated all project components, including:
- JSON file persistence layer with proper file I/O handling
- Repository and service layer logic
- Expense CRUD functionality (create, read, update, delete)
- Category filtering and total expense calculations
- Delete functionality with proper UUID handling
- Input validation and error handling
- Automated test suite with full coverage
- OpenAPI configuration with custom documentation
- Project structure and dependency configuration

## 2. What I Validated or Changed

I did not copy AI output directly into the final project without verification. During development I:

- **Fixed UUID handling:** AI initially generated code using string comparison for UUIDs, which caused delete operations to fail. I corrected this to use proper UUID object comparison so expenses stored in the JSON file could be deleted correctly.
- **Debugged Python package/import issues:** Adjusted the project structure and import paths until the application and tests worked correctly in isolation.
- **Configured and verified the pytest test suite:** Ensured all tests pass and provide meaningful coverage of the API endpoints.
- **Added response models, endpoint summaries, descriptions, and examples:** Improved the generated OpenAPI documentation beyond AI's initial suggestions.
- **Restored validation constraints for request models:** After identifying failing test cases, I added back necessary field validations that AI had initially omitted for simplicity.
- **Verified every endpoint manually using Swagger UI:** Confirmed the automated tests passed before submission.

## 3. AI Suggestions I Chose Not to Use

I intentionally chose not to use several suggestions because they were unnecessary for the assignment or conflicted with the requirements:

- **Database (SQLite/PostgreSQL):** AI suggested adding a database layer with SQLAlchemy, but I kept JSON file storage because the assignment explicitly allows local file storage and it simplified the implementation without losing functionality.
- **Authentication and authorization:** AI suggested adding JWT-based authentication, but I kept the project focused on the required CRUD functionality instead of adding features outside the assignment scope.
- **Advanced caching with Redis:** AI suggested implementing Redis caching for performance, but this was unnecessary for the scale of this assignment and would have added unnecessary complexity.
- **Async/await throughout:** AI suggested making all endpoints async, but I kept synchronous endpoints where async provided no benefit for this use case.
- **Additional features (budget tracking, recurring expenses, analytics):** I declined suggestions to add features beyond the core expense tracking requirements to keep the project focused and within scope.

## Final Notes

AI was used as a programming assistant for design discussions, debugging guidance, documentation, and code review. I validated the generated suggestions, fixed issues encountered during development, and ensured the final implementation, documentation, and tests worked correctly before submission.

**Estimated AI contribution:** Approximately 30-40% of initial code scaffolding was AI-assisted; 100% of the final code was reviewed, tested, and modified by me.