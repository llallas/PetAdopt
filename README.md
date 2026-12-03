# Pet Adoption System — Phase 4

## Team Member Contributions
- Elias: Implemented Create, Update, and Delete routes, controllers, managers, and templates for the `adopter` domain and updated shared templates/CSS.

- Carolyn: Implemented Create, Update, and Delete routes, controllers, managers, and templates for the `shelter` and `breed` domains and updated shared templates/CSS. 

- Both: Upgraded all models to SQLAlchemy 2.0 (`Mapped`, `mapped_column`, `relationship`), refactored queries to `select()` + `db.session`, and implemented the centralized exception hierarchy in `app/errors.py`. 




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


## Features Implemented and How to Test Them (Include URLs)

### Shelters

- List, filter by city, sort and limit results:
  http://127.0.0.1:5000/shelters/
- Create a shelter:
  http://127.0.0.1:5000/shelters/create
- View shelter details and related pets:
  http://127.0.0.1:5000/shelters/1
- Edit a shelter:
  http://127.0.0.1:5000/shelters/1/edit
- Open the deletion confirmation page:
  http://127.0.0.1:5000/shelters/1/delete

To test changes, create a temporary shelter, edit its name and delete it. Confirm the changes appear in the list. Submitting a three-digit ZIP code should display a validation error. Deleting a shelter with pets should be blocked.

### Breeds

- List and search breeds using all or any keywords:
  http://127.0.0.1:5000/breeds/
- Create a breed:
  http://127.0.0.1:5000/breeds/create
- View breed details and related pets:
  http://127.0.0.1:5000/breeds/1
- Edit a breed:
  http://127.0.0.1:5000/breeds/1/edit
- Open the deletion confirmation page:
  http://127.0.0.1:5000/breeds/1/delete

Create a temporary breed, edit it and delete it. Use the temporary record's ID for editing and deletion. Deleting a breed assigned to pets should be blocked.

### Adopters

- List, search, and sort adopters:
  http://127.0.0.1:5000/adopters/
- Create an adopter:
  http://127.0.0.1:5000/adopters/create
- View adopter details and related applications:
  http://127.0.0.1:5000/adopters/1
- Edit an adopter:
  http://127.0.0.1:5000/adopters/1/edit
- Open the deletion confirmation page:
  http://127.0.0.1:5000/adopters/1/delete

Create a temporary adopter, edit it and delete it. Use the temporary record's ID for editing and deletion. Deleting an adopter with applications should be blocked.

### Pets

- Filter, sort, limit, and view pets:
  http://127.0.0.1:5000/pets/
- View pet details and related records:
  http://127.0.0.1:5000/pets/1

Test the breed, sex, and spay/neuter filters separately. Test name sorting in both directions and enter 2 as the result limit. Open a pet's details and follow its shelter and breed links.

## Notes for Instructor and TA

- The included database is pet_adoption.sqlite.
- Phase 4 create, update, and delete operations apply to Shelter, Breed, and Adopter.
- Deletion requires confirmation and is blocked when a record has related pets or applications.
- The create, update, delete, validation, deletion protection, and missing-record checks described above were tested successfully.
- Explanations of corrections from Phase 3 are also provided separately in Canvas submission comments.
