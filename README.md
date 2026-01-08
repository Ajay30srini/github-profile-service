1. Project Overview

This project implements a RESTful API using FastAPI and PostgreSQL that fetches GitHub user profile data from the GitHub public API, stores it locally, and provides CRUD operations on the stored data. The service demonstrates external API integration, strict validation, error handling, and testing.

2.Problem Understanding & Assumptions

(A) Interpretation
The objective of this assessment is to build a stateful REST API that integrates with an external service, enforces strict validation, interacts with a PostgreSQL database, and demonstrates clean architecture, testing practices, and clear documentation.

(B) Use Case Chosen
I implemented a “GitHub Profile Sync Service” where GitHub user data is fetched once from the GitHub public API and stored locally for further CRUD operations.

(c)Assumptions

(i) The GitHub public API is assumed to be available but may experience downtime or rate limiting.

(ii) Authentication and authorization are not implemented as they were not required.

(iii) Only selected GitHub profile fields are persisted to keep the database schema simple.

(iv) Updates do not re-fetch data from GitHub to avoid unnecessary external API calls.

(v) External API failures are handled gracefully without exposing internal details.

3..Design Decisions

(A) Database Design
PostgreSQL was chosen for its reliability and support for structured data. The github_profiles table stores both external GitHub data and internal metadata. A unique index on username ensures data integrity and prevents duplicates.

(B) Project Structure
The project follows a layered architecture separating API routes, service logic, database access, and schemas to improve maintainability and testability

(c) Validation Logic
Pydantic models are used for request and response validation. Additional business validations such as duplicate username checks and empty update prevention are enforced at the service layer.

(d) Exxternal api design

The GitHub public API is accessed using HTTPX with timeouts configured. External failures are mapped to meaningful HTTP responses such as 404 or 503.

4..Solution Approach

(i) Client sends request to the API.

(ii) Request data is validated using Pydantic.

(iii) Business logic is executed in the service layer.

(iv) External API is called when required.

(v) Data is persisted in PostgreSQL.

(vi) Response is returned to the client.

5.. Error Handling Strategy

Global exception handlers are used to ensure consistent error responses.

6.. Testing Strategy

Unit tests cover isolated business logic and external API handling. Integration tests verify end-to-end API behavior using mocked external services and database sessions.

7. How to run the project 
Include:

(i) Python version

(ii) Setup steps

(iii) Environment variables(Configure .env)

8..Example API Calls
POST example

GET example

Swagger link








