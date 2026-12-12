import keyword

# Listing of all possible-keywords in python-language.
print("List of all-keywords are:")
print(keyword.kwlist)
"""
Categorizing all-keywords based on context:
    Value Keywords = {"True", "False", "None"}.
    Operator Keywords = {"and", "or", "not", "is", "in"}.
    Control-Flow Keywords = {"if", "else", "elif", "for", "while", "break, "continue", "pass", "try"}
                            {"except", "finally", "raise", "assert"}.
    Function and Class = {"def", "return", "lambda", "yield", "class"}.
    Context-Management = {"with", "as"}.
    Import and Module = {"import", "from"}.
    Scope and Namespace = {"global", "nonlocal"}.
    Async Programming = {"async", "await"}.
"""
"""
Keywords versus Identifiers:
    [Reserved-words in Python that have a specific-meaning.] = [Names given to variable, functions, classes, etc.]
    [Cannot be used as variable-names.] = [Can be used as variable-names if not a keyword.]
    [Examples:if, else, for, while] = [Examples:x, number, sum, result]
    [Part of the python-syntax.] = [User-defined, meaningful-names in the code.]
    [They cannot be redefined or changed.] = [Can be defined and redefined by the programmer.]
"""
"""
Variables versus Keywords:
    [Used to store-data.] = [Reserved-words with predefined-meanings in Python.]
    [Can be created, modified, and deleted by the programmer.] = [Cannot be modified or used as variable-names.]
    [Examples:x, age, name] = [Examples:if, while, for]
    [Hold values that are manipulated in the program.] = [Used to define the structure of the [python-code.]
    [Variable-names must follow naming-rules but are otherwise-flexible.] = [Fixed by Python-language and cannot be altered.]
"""
