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