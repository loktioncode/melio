# Bookstore PoC API

A minimal FastAPI proof-of-concept that models a self-publishing bookstore. The API provides JWT-secured author management endpoints alongside a public book catalog. Books are automatically published upon creation and can be unpublished by their authors.

## Features

- **JWT Authentication**: Secure token-based authentication for authors
- **User Management**: User registration with pseudonym support
- **Book Management**: Create and unpublish books (books are automatically published on creation)
- **Public Catalog**: Public book listing with full-text search functionality
- **In-Memory Storage**: Simple in-memory data storage for prototyping
- **Automated Testing**: Comprehensive pytest test suite
- **Containerized**: Docker/podman-compatible container setup

## Dependencies and Tools

### Required Dependencies
- **Docker or Podman**

**Access the API**:
   - API Base: `http://127.0.0.1:8000/`
   - Interactive Docs: `http://127.0.0.1:8000/docs` (Swagger UI)

### Seed Data

The application automatically seeds demo data on startup:

**Demo Users:**
- Username: `alice` / Password: `password123` / Pseudonym: `A. Storyteller`
- Username: `bob` / Password: `password123` / Pseudonym: `B. Narrator`

**Demo Books:**
- "The FastAPI Journey" by A. Storyteller
- "Microservices in Practice" by B. Narrator

## Container Deployment

### Using Docker Compose

```bash
docker compose up --build
```

### Using Podman Compose

1. **Initialize podman machine** (if not already done):
   ```bash
   podman machine init
   podman machine start
   ```

2. **Build and run**:
   ```bash
   podman-compose up --build -d
   ```

3. **View logs**:
   ```bash
   podman-compose logs -f
   ```



The API will be available on `http://localhost:8000/`.

## Running Tests

### Running Tests Locally

Run the test suite after activating your virtual environment:

```bash
pytest
```

For verbose output:
```bash
pytest -v
```

### Running Tests Against a Running Container

When the container is running, you can run tests in several ways:

#### Option 1: Execute Tests Inside the Container (Recommended)

Run tests inside the running container. This ensures tests run in the same environment as the containerized API:

**Using Docker:**
```bash
docker compose exec api pytest
```

**Using Podman:**
```bash
podman-compose exec api pytest
```

For verbose output:
```bash
docker compose exec api pytest -v
# or
podman-compose exec api pytest -v
```

### Configuration

Set environment variables in `docker-compose.yml` or via environment:

```yaml
environment:
  - JWT_SECRET_KEY=your-production-secret-key
```


## Productionization Recommendations

This section outlines recommendations for extending this proof-of-concept into a production-ready system.

### 1. Database Integration

**Current State**: In-memory storage (data lost on restart)

**Recommendations**:
- **Replace in-memory storage with a persistent database**:
  - Use **PostgreSQL** or **MySQL** for relational data
  - Consider **SQLAlchemy** ORM for database abstraction
- **Implement database indexing** on frequently queried fields (username, author_id, published status)

### 2. Authentication & Security Enhancements

**Current State**: Basic JWT authentication with password hashing

**Recommendations**:
- **Implement refresh tokens** for longer session management
- **Add rate limiting** to prevent brute-force attacks
- **Implement password complexity requirements**
- **Add email verification** for user registration

### 3. Data Validation & Error Handling

**Current State**: Basic Pydantic validation

**Recommendations**:
- **Add comprehensive input validation** for all endpoints
- **Implement structured error responses** with error codes

### 4. Caching & Performance

**Current State**: No caching, direct database queries

**Recommendations**:
- **Implement Redis** for caching frequently accessed data
- **Add caching for**:
  - Published book listings
  - User authentication tokens
  - Search results


### 5. Search Functionality

**Current State**: Basic string matching search

**Recommendations**:
- **Integrate Elasticsearch** or **Apache Solr** for full-text search
- **Implement advanced search features**:
  - Filter by price range
  - Sort by price, date, popularity
  - Faceted search (by author, category, etc.)

### 6. Monitoring & Logging

**Current State**: Basic application logging

**Recommendations**:
- **Add error tracking** (Sentry, etc)
- **Implement health check endpoints** for load balancers
- **Add metrics collection**:
  - Request rates
  - Response times
  - Error rates
  - Database query performance

### 7. API Documentation
- **Add API versioning** (e.g., `/v1/books`)


### 8. Testing
- **Add test coverage reporting** (pytest-cov)


