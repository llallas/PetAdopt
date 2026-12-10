# Pet Adoption System — Phase 5

## Team Member Contributions
- Elias: Fixed dedicated handle_exceptions() method to the Shelter, Breed, and Adopter. Updated navigation and management buttons, added manager-level exception handlers and tested User, Admin, and Manager permissions.

- Carolyn: Implemented registration, login, logout, password hashing, session management, route protection and role-based access control.


## Instructions for Installing Dependencies

1. Open a terminal in the project folder and create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

2. Activate it on macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

   On Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Make sure `pet_adoption.sqlite` is beside `main.py`, then start the app:

   ```bash
   python main.py
   ```
   
5. Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser. Use the navigation links to view Shelters, Breeds, and Adopters.


## Features Implemented and How to Test Them (URLs Included)

### Registration

URL: http://127.0.0.1:5000/auth/register

- Register using a full name, unique username, unique email, and password.
- Successful registration logs the user in and redirects to Home.
- New accounts receive the User role.
- Try an existing username or email to confirm duplicate registration is rejected.
- Passwords are hashed with bcrypt before storage.

### Login and Logout

Login: http://127.0.0.1:5000/auth/login

Logout: http://127.0.0.1:5000/auth/logout

- Log in using a registered account.
- Enter an incorrect password to confirm an error message appears.
- Navigate between pages and refresh to confirm the login session persists.
- Open Logout and confirm to end the session.
- Navigation shows Logout when authenticated and Login/Register when logged out.

### Role-Based Access Control

| Role | Permissions |
|---|---|
| Visitor | Browse list and detail pages; register and log in |
| User | Browse list and detail pages; log out |
| Manager | Browse and create, edit, or delete Shelters, Breeds, and Adopters |
| Admin | Browse and create, edit, or delete Shelters, Breeds, and Adopters |

Management routes use `@login_required` and `@role_required`.
Management buttons are hidden from visitors and regular users.

Test these URLs while logged out:

- http://127.0.0.1:5000/shelters/create
- http://127.0.0.1:5000/breeds/1/edit
- http://127.0.0.1:5000/adopters/1/delete

Each should redirect to Login with a message.

Repeat while logged in as `testuser`. Access should be denied with a permission message.

Log in as `testadmin` or `testmanager`. Management controls and routes should be available.

### Shelter, Breed, and Adopter Management

- Shelters: http://127.0.0.1:5000/shelters/
- Breeds: http://127.0.0.1:5000/breeds/
- Adopters: http://127.0.0.1:5000/adopters/

As an Admin or Manager, create a temporary record, edit it, and delete it through the confirmation page in each domain.

Use temporary records for successful deletion tests. Shelters and Breeds with related pets, and Adopters with applications, cannot be deleted.

### Searching, Filtering, and Related Records

- Pets: http://127.0.0.1:5000/pets/
  Test breed, sex, and spay/neuter filters, sorting, and result limits.
- Shelters: http://127.0.0.1:5000/shelters/
  Test city filtering, sorting, and result limits.
- Breeds: http://127.0.0.1:5000/breeds/
  Test keyword searches using all or any terms.
- Adopters: http://127.0.0.1:5000/adopters/
  Test name/email searches and name sorting.

Open detail links to view related pets, shelters, breeds, vaccinations, and applications.

### Exception Handling

- Duplicate registration and incorrect credentials display friendly messages.
- Unauthenticated and unauthorized access receive appropriate redirects and messages.
- Shelter, Breed, and Adopter managers send operation errors through dedicated `handle_exceptions()` methods.
- Centralized handlers in `app/errors.py` display application and database errors.
- Failed database operations are rolled back.

## Notes for Instructor and TA

- The included database is `pet_adoption.sqlite`, including the `users` table.
- User accounts are separate from Adopter records.
- Public registration assigns the User role; privileged roles are assigned separately.
- The following accounts are provided for testing:

  | Username | Role | Test Password |
  |---|---|---------------|
  | testuser | User | Password      |
  | testadmin | Admin | pASSWORD      |
  | testmanager | Manager | Password      |

- Registration, login, logout, duplicate-account checks, session persistence, role restrictions, and Admin/Manager create/edit/delete operations were tested.
- Stored passwords were checked for a bcrypt hash prefix.
- Explanation of corrections from Phase 4 are provided separately in Canvas submission comments.
