class Python:
    def __init__(self,no_of_topics,no_of_datatypes):
        self.no_of_topics=no_of_topics
        self.no_of_datatypes=no_of_datatypes
    def usage(self):
        print("real world entity")
    def level(self):
        print("high level")
py=Python(4,5)
print(py.no_of_topics,py.no_of_datatypes)
py.level()
hl=Python(4,5)
print(hl.no_of_topics,hl.no_of_datatypes)
hl.usage()