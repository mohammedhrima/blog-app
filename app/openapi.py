"""OpenAPI spec for the JSON API, served at /apispec.json and rendered by Swagger UI."""

spec = {
    "openapi": "3.0.0",
    "info": {
        "title": "Blog App API",
        "version": "1.0.0",
        "description": "JSON endpoints of the blog app (auth + users + news). "
        "The /signup, /login and /home pages are server-rendered HTML.",
    },
    "servers": [{"url": "http://localhost:5000"}],
    "paths": {
        "/": {
            "get": {
                "tags": ["Pages"],
                "summary": "Signup page (HTML)",
                "responses": {"200": {"description": "Rendered signup page"}},
            }
        },
        "/home": {
            "get": {
                "tags": ["Pages"],
                "summary": "Home page / news feed (HTML)",
                "responses": {"200": {"description": "Rendered home page"}},
            }
        },
        "/signup": {
            "get": {
                "tags": ["Pages"],
                "summary": "Signup page (HTML)",
                "responses": {"200": {"description": "Rendered signup page"}},
            },
            "post": {
                "tags": ["Auth"],
                "summary": "Create an account",
                "description": "Register a new user. On success redirects (302) to /login. "
                "Accepts form data (the signup page posts a form).",
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/x-www-form-urlencoded": {
                            "schema": {"$ref": "#/components/schemas/Signup"}
                        }
                    },
                },
                "responses": {
                    "302": {"description": "Account created — redirect to /login"},
                    "200": {"description": "Signup page re-rendered (validation error)"},
                },
            },
        },
        "/login": {
            "get": {
                "tags": ["Pages"],
                "summary": "Login page (HTML)",
                "responses": {"200": {"description": "Rendered login page"}},
            },
            "post": {
                "tags": ["Auth"],
                "summary": "Log in (form or JSON)",
                "description": "Send JSON to receive the user object (200) or 401 on bad "
                "credentials. A form post redirects (302) to /home on success.",
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {"$ref": "#/components/schemas/Credentials"}
                        },
                        "application/x-www-form-urlencoded": {
                            "schema": {"$ref": "#/components/schemas/Credentials"}
                        },
                    },
                },
                "responses": {
                    "200": {"description": "Authenticated user (JSON)"},
                    "302": {"description": "Form login success — redirect to /home"},
                    "401": {"description": "Invalid username or password"},
                },
            },
        },
        "/users": {
            "get": {
                "tags": ["Users"],
                "summary": "List all users (id, username, email)",
                "responses": {"200": {"description": "Array of users"}},
            }
        },
        "/news": {
            "get": {
                "tags": ["News"],
                "summary": "List news articles",
                "responses": {"200": {"description": "Array of news articles"}},
            }
        },
        "/apispec.json": {
            "get": {
                "tags": ["Meta"],
                "summary": "OpenAPI spec (this document)",
                "responses": {"200": {"description": "The OpenAPI spec served to Swagger UI"}},
            }
        },
    },
    "components": {
        "schemas": {
            "Credentials": {
                "type": "object",
                "required": ["username", "password"],
                "properties": {
                    "username": {"type": "string", "example": "john"},
                    "password": {"type": "string", "example": "secret123"},
                },
            },
            "Signup": {
                "type": "object",
                "required": ["username", "email", "password", "confirm_password"],
                "properties": {
                    "username": {"type": "string", "example": "john"},
                    "email": {"type": "string", "example": "john@example.com"},
                    "password": {"type": "string", "example": "secret123"},
                    "confirm_password": {"type": "string", "example": "secret123"},
                },
            },
        }
    },
}
