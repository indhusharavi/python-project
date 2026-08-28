try:
    dict={"berry":1,"cherry":2}
    print(dict["kivi"])
except KeyError:
    print("Error: the key is doesb't exist")
finally:
    print("it is a finally block")