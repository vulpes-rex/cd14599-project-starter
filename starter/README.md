# Udatracker Starter Code

This directory contains the starter code for the Udatracker project. The initial structure of directories and files is described below.

```
.
├── backend
│   ├── __init__.py
│   ├── app.py
│   ├── in_memory_storage.py
│   ├── order_tracker.py
│   ├── requirements.txt
│   └── tests
│       ├── __init__.py
│       ├── test_api.py
│       └── test_order_tracker.py
├── frontend
│   ├── css
│   │   └── style.css
│   ├── index.html
│   └── js
│       └── script.js
├── pytest.ini
└── README.md
```

# Reflection
    * One design decision i made was to create order specific exceptions to be able to bubble errors up through the API through try catch statements to handle returning the correct status code
    * One testing insight i had was how python handles dictionaries and dict_values that led to me refactoring returns on the ones that return lists
    * If i continued the project, I would continue to write more tests to drive new features, such as stricter update status values, or deleting orders.