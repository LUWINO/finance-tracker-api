finance-tracker-api
===================

A simple finance tracker API built with FastAPI and SQLAlchemy.

The API allows users to create, read, update, and delete expenses.

## Getting Started
To get started with the project, follow these steps:
CLONE THE REPOSITORY
## How to setup the virutal environment
1. Make sure you have Python 3.10 or higher installed on your computer.
2. Open your terminal or command prompt and navigate to the directory where you have cloned the repository.
3. Run the following command to create a virtual environment:

```
python -m venv venv
```

4. Activate the virtual environment:

```
venv\Scripts\activate

```
### Installing dependencies
5. Install the required dependencies by running the following command:

```
pip install -r requirements.txt
```

### Running the application
6. To run the application, use the following command:

```
uvicorn app.main:app --reload
```

7. The application will be running on http://127.0.0.1:8000.

8. To stop the application, press Ctrl+C.

9. To deactivate the virtual environment, run the following command:

```
deactivate
```

10. To remove the virtual environment, run the following command:

```
rm -rf venv

```
## Testing the application
11. To run the tests, use the following command in the terminal(make sure you are in the root directory of the project):

```
python -m pytest tests -v
```


## Contributing
Contributions are welcome! If you find any issues or have suggestions for improvements, please open an issue or submit a pull request on the GitHub repository.

## License
This project is licensed under the MIT License. See the LICENSE file for more information.