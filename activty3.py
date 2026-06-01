class file1():
    def confidentiality(self):
        print("medium")
    def commisioned(self):
        print("2001")
    def info(self):
        print("unsure")
class file2():
    def confidentiality(self):
        print("high")
    def commisioned(self):
        print("2008")
    def info(self):
        print("pigeon robot 6.1.08")

access1=file1()
access2=file2()

for file in (access1,access2):
    file.confidentiality()
    file.commisioned()
    file.info()