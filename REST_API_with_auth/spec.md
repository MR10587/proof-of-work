Build a JSON API for a shared reading list. Users sign up, log in, add books, and share lists with other users. You will practise data modelling, authentication, authorisation, validation and tests, then deploy it with a public API doc.

Resources: users, lists, items, shares.

Method and path	Behaviour
    POST /auth/signup	Create user with email and password (min 12 chars). Returns 201.
    POST /auth/login	Returns a short-lived access token and a refresh token.
    POST /lists	Create a list owned by the caller.
    GET /lists	Lists the caller owns or has been shared. Paginated with a cursor.
    POST /lists/{id}/items	Add {title, author, status}. Status is want, reading or done.
    PATCH /items/{id}	Update status.
    POST /lists/{id}/shares	Share with another user as viewer or editor.
    GET /health	Returns 200 when the database is reachable.
    Rules:

Passwords stored with a slow, salted hash from a maintained library. Never log passwords or tokens.

A user must never see or change a list they do not own or were not shared on. Return 404, not 403, for lists they cannot see.

Viewers cannot modify. Editors cannot share further or delete the list.

Validate all input and return errors as { "error": { "code", "message" } }.

Limit login attempts per account and IP.

Non-goals: OAuth providers, email verification, front end.